import streamlit as st
import imaplib
import email
import re
from bs4 import BeautifulSoup
from email.header import decode_header
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline

# Email body extraction
def get_email_body(msg):
    body = ""
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() in ["text/plain", "text/html"]:
                charset = part.get_content_charset()
                payload = part.get_payload(decode=True)
                if payload:
                    try:
                        body += payload.decode(charset or "utf-8", errors="replace")
                    except Exception:
                        body += payload.decode("utf-8", errors="replace")
    else:
        payload = msg.get_payload(decode=True)
        if payload:
            charset = msg.get_content_charset()
            try:
                body += payload.decode(charset or "utf-8", errors="replace")
            except Exception:
                body += payload.decode("utf-8", errors="replace")
    return body

# Text cleanup helpers
def html_to_text(html: str) -> str:
    if not html or not isinstance(html, str):
        return ''
    soup = BeautifulSoup(html, 'html.parser')
    for s in soup(['script', 'style']):
        s.decompose()
    return soup.get_text(separator=' ').strip()

def remove_quoted_reply(text: str) -> str:
    markers = [r'\nOn .* wrote:', r'-----Original Message-----', r'\nFrom: .*', r'\nSent: .*']
    for m in markers:
        match = re.search(m, text)
        if match:
            text = text[:match.start()]
    return text

def remove_signature(text: str) -> str:
    sig_markers = ['\n--', '\nRegards,', '\nBest regards,', '\nSincerely,']
    for marker in sig_markers:
        match = re.search(marker, text, flags=re.IGNORECASE)
        if match:
            text = text[:match.start()]
    return text

def preprocess_text(text: str) -> str:
    """Clean, normalize, and prepare email text."""
    if not text or not isinstance(text, str):
        return ''
    if '<html' in text.lower():
        text = html_to_text(text)
    text = remove_quoted_reply(text)
    text = remove_signature(text)
    text = re.sub(r'\S+@\S+', '', text)     # remove emails
    text = re.sub(r'http\S+', '', text)     # remove URLs
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).lower().strip()
    return text

# Fetch emails via IMAP
def fetch_emails(user, password, n=5, imap_server="imap.gmail.com"):
    mails = []
    imap = imaplib.IMAP4_SSL(imap_server)
    imap.login(user, password)
    imap.select("inbox")

    status, messages = imap.search(None, "ALL")
    email_ids = messages[0].split()
    latest_ids = email_ids[-n:]

    for eid in reversed(latest_ids):
        res, msg = imap.fetch(eid, "(RFC822)")
        for response in msg:
            if isinstance(response, tuple):
                msg_obj = email.message_from_bytes(response[1])

                subject, encoding = decode_header(msg_obj["Subject"])[0]
                if isinstance(subject, bytes):
                    subject = subject.decode(encoding if encoding else "utf-8")

                body = get_email_body(msg_obj)
                body = preprocess_text(body)

                mails.append({"subject": subject, "body": body})

    imap.logout()
    return mails

# Summarizer setup
@st.cache_resource
def load_summarizer():
    MODEL_NAME = "t5-small"
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
    return pipeline("summarization", model=model, tokenizer=tokenizer)

summarizer = load_summarizer()

def summarize_text(text):
    if not text:
        return "No content to summarize."
    summary = summarizer(text, max_length=100, min_length=30, do_sample=False)
    return summary[0]['summary_text']

# Streamlit UI
st.set_page_config(page_title="Email Summarizer", layout="wide")

st.title("📧 Email Summarizer")
st.write("Automatically fetch and summarize your latest emails.")

st.sidebar.header("Login Details")
email_user = st.sidebar.text_input("Email Address")
email_pass = st.sidebar.text_input("App Password", type="password")
num_emails = st.sidebar.slider("Number of Emails", min_value=1, max_value=20, value=5)

if st.sidebar.button("Fetch & Summarize"):
    if not email_user or not email_pass:
        st.error("⚠️ Please enter your email and app password.")
    else:
        with st.spinner("Fetching emails..."):
            try:
                emails = fetch_emails(email_user, email_pass, n=num_emails)
                if not emails:
                    st.warning("No emails found.")
                else:
                    for i, e in enumerate(emails, start=1):
                        with st.expander(f"📩 Email {i}: {e['subject']}"):
                            st.subheader("Original Email")
                            st.write(e["body"][:2000] + "..." if len(e["body"]) > 2000 else e["body"])
                            st.subheader("📝 Summary")
                            summary = summarize_text(e["body"])
                            st.success(summary)
            except Exception as ex:
                st.error(f"❌ Error fetching emails: {ex}")