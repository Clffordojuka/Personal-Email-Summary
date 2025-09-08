# 📧 Email Summarizer

An interactive **Streamlit application** that connects to your email inbox, fetches recent emails via **IMAP**, cleans and preprocesses the text, and generates concise **AI-powered summaries** using a **T5 Transformer model**.

This tool helps you quickly scan your inbox by turning long, noisy emails into short, meaningful summaries.

---

## 🚀 Features

* 🔐 Secure login with **IMAP credentials** (app-specific password recommended).
* 📥 Fetch **latest N emails** from your inbox.
* 🧹 Preprocessing pipeline:

  * HTML → plain text conversion
  * Quoted reply removal
  * Signature removal
  * URL & email address cleaning
* 🤖 **T5-based summarizer** powered by Hugging Face `transformers`.
* 🎨 Clean **Streamlit UI** with expanders for each email.
* ⚡ Caching for faster model loading.

---

## 🛠️ Tech Stack

* [Streamlit](https://streamlit.io/) → UI framework
* [IMAP](https://tools.ietf.org/html/rfc3501) → Email fetching
* [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) → HTML parsing
* [Transformers](https://huggingface.co/transformers/) → Summarization (T5-small)
* [PyTorch](https://pytorch.org/) → Model backend

---

## 📂 Project Structure

```
Email-Summarizer/
│── .streamlit/          # Streamlit configuration files
│── .venv/               # Virtual environment (ignored in git)
│── src/                 # Source code
│   ├── main.py          # Streamlit app entry point
│   └── summarizer.ipynb # Jupyter notebook for summarization experiments
│── .python-version      # Python version file
│── pyproject.toml       # Project configuration (managed by uv)
│── uv.lock              # Lockfile for reproducible installs
│── README.md            # Project documentation
```

---

## ⚡ Installation & Setup

### 1️⃣ Clone the repo

```bash
git clone https://github.com/your-username/email-summarizer.git
cd email-summarizer
```

### 2️⃣ Install dependencies

Using **uv** (recommended):

```bash
uv add streamlit imaplib2 beautifulsoup4 transformers torch accelerate
```

Or using pip:

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the app

```bash
uv run streamlit run app.py
```

---

## 🔑 Email Setup

* For **Gmail**:

  1. Enable **IMAP** in Gmail settings.
  2. Generate an **App Password** under *Google Account → Security → App Passwords*.
  3. Use your Gmail address + app password in the sidebar.

* For **Outlook / Yahoo / others**:

  * Ensure IMAP is enabled.
  * Use app-specific passwords if available.

---

## 📸 Screenshot

![App Screenshot](screenshots/Capture.PNG)

---

## 📊 Example Workflow

1. Enter email + app password in sidebar.
2. Select number of emails (1–20).
3. Click **Fetch & Summarize**.
4. Expand each email to view:

   * 📜 Original Email
   * 📝 AI-generated summary

---

## 🚧 Roadmap

* [ ] Add support for **multiple email providers**.
* [ ] preprocesses email for **email cleaning and text extraction**.
* [ ] summarizes emails for **email summarization**
* [ ] Deploy to **Streamlit Cloud**.

---

## 🤝 Contributing

Pull requests are welcome! Please fork the repo and submit a PR.

---

## Author
Clifford Ojuka - Data Science