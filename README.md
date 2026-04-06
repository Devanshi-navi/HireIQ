# 🤖 HireIQ — AI Recruitment Assistant

An intelligent recruitment automation system powered by LangChain and Groq.

## 🚀 Features
- 📋 **JD Parser** — Extracts key requirements from job descriptions
- 👤 **CV Parser** — Analyzes candidate resumes automatically  
- 🎯 **Smart Scoring** — Ranks candidates by match percentage
- 📧 **Email Generator** — Creates personalized emails for each candidate
- 🖥️ **Beautiful UI** — Clean beige and brown themed interface

## 🛠️ Tech Stack
| Tool | Purpose |
|------|---------|
| Groq API | Free LLM (Llama 3.3) |
| LangChain | Agent framework |
| Gradio | Web UI |
| Python | Core language |

## ⚡ Quick Start

### 1. Install dependencies
```bash
pip install langchain-core langchain-groq gradio PyPDF2
```

### 2. Get free Groq API key
👉 https://console.groq.com

### 3. Run the app
```bash
python app.py
```

## 📸 Demo
> Paste Job Description + Candidate CVs → Get instant rankings + personalized emails!

## 🔧 How It Works
1. HR pastes a Job Description
2. HR pastes multiple Candidate CVs separated by ---
3. AI analyzes and scores each candidate
4. Rankings appear with detailed analysis
5. Click Generate Emails → Personalized emails ready!

## 👨‍💻 Built By
Built as an AI portfolio project targeting Netherlands tech companies.

## 📄 License
MIT License
