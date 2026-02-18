# 🌐 TransLingua – AI-Powered Multi-Language Translator

## 📖 Overview

**TransLingua** is an AI-powered multilingual translation web application designed to deliver fast, accurate, and context-aware translations in real time.

Built with **Python** and **Streamlit**, and powered by **Google**'s **Gemini** AI model, TransLingua provides a clean and intuitive interface where users can:

* Enter text for translation
* Select source and target languages
* Instantly receive high-quality translated output

The platform emphasizes simplicity, performance, and secure API handling, making it suitable for students, developers, researchers, and language enthusiasts.

---

## 📂 Project Structure

```
TransLingua-AI-Powered-Multi-Language-Translator/
│
├── app.py              # Main Streamlit application
├── .env                # Environment variables (API keys - not tracked)
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

---

## 🛠 Technology Stack

* **Python**
* **Streamlit**
* **Google Generative AI (Gemini API)**
* **python-dotenv**

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally:

### 1️⃣ Clone the Repository

```bash
git clone <your-repository-link>
cd TransLingua-AI-Powered-Multi-Language-Translator
```

### 2️⃣ Create & Activate Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # For Windows
```

*(For macOS/Linux use: `source venv/bin/activate`)*

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables

Create a `.env` file in the root directory and add:

```
GOOGLE_API_KEY=your_gemini_api_key
```

### 5️⃣ Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your default browser.

---

## 🔍 How It Works

1. The user enters text into the input field.
2. The user selects the source and target languages.
3. The application securely sends the request to the Gemini AI model.
4. The AI processes the prompt and returns a context-aware translation.
5. The translated output is displayed instantly on the interface.

---

## 🔐 Security & Best Practices

* **Do NOT upload the `.env` file to GitHub.**
* Keep your API key confidential.
* Be aware that Gemini API usage may incur charges depending on your billing plan.

---

## 🚀 Future Enhancements

* Dynamic language selection
* Speech-to-Text functionality
* Text-to-Speech output
* Translation history tracking
* Enhanced validation and error handling
* Improved UI/UX design

---

## 🤝 Contribution

Contributions, suggestions, and improvements are welcome.
Feel free to fork the repository and submit a pull request.

---

## 📜 License

This project is intended for educational and demonstration purposes.


