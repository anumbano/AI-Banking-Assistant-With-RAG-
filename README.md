# 🏦 AI Banking Assistant — RAG-Powered Q&A System

An intelligent AI-powered banking assistant built using **Retrieval-Augmented Generation (RAG)**. Upload your bank documents (PDFs) and ask questions — the system retrieves relevant context and answers using Google Gemini LLM.

---

## 🚀 Demo

> *Ask any banking question → System searches your documents → Gemini LLM answers from context only*

---

## ✨ Features

- 📄 **PDF Document Ingestion** — Load and process multiple banking PDF documents automatically
- 🔍 **Semantic Search** — Uses HuggingFace embeddings to find the most relevant document chunks
- 🧠 **RAG Pipeline** — Retrieves context from ChromaDB and passes it to Gemini LLM
- 💬 **Streamlit UI** — Clean, simple web interface to ask questions and get instant answers
- 🔒 **Grounded Answers** — LLM answers ONLY from provided documents, no hallucination
- ⚡ **ChromaDB Vector Store** — Fast and persistent local vector database

---

## 🏗️ Architecture

```
Banking PDFs
     │
     ▼
PyPDFLoader → Text Splitter (chunks) → HuggingFace Embeddings → ChromaDB
                                                                      │
                                                                      ▼
User Question → HuggingFace Embeddings → Semantic Search → Top 3 Chunks
                                                                      │
                                                                      ▼
                                                 Gemini 2.5 Flash LLM
                                                          │
                                                          ▼
                                                   Final Answer
                                                          │
                                                          ▼
                                                  Streamlit UI
```

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| LLM | Google Gemini 2.5 Flash |
| Embeddings | HuggingFace `all-MiniLM-L6-v2` |
| Vector Store | ChromaDB |
| RAG Framework | LangChain |
| PDF Loader | PyPDFLoader |
| Frontend | Streamlit |
| Language | Python 3 |

---

## 📂 Project Structure

```
ai-banking-assistant/
├── app.py               # Streamlit web interface
├── rag_pipeline.py      # RAG pipeline: retrieval + Gemini LLM
├── ingest.py            # PDF loading, chunking & vector DB creation
├── requirements.txt     # Python dependencies
├── .env                 # API keys (not committed)
├── data/
│   └── banking_docs/    # Place your PDF files here
└── vectordb/            # ChromaDB persistent storage (auto-created)
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/anumbano/ai-banking-assistant.git
cd ai-banking-assistant
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_google_gemini_api_key_here
```
Get your free Gemini API key at: [Google AI Studio](https://aistudio.google.com/)

### 5. Add your banking documents
```
Place your PDF files inside:
data/banking_docs/
```

### 6. Ingest documents (run once)
```bash
python ingest.py
```

### 7. Run the app
```bash
streamlit run app.py
```

---

## 💡 How It Works

1. **Ingestion** (`ingest.py`): PDFs are loaded, split into 1000-character chunks with 200-character overlap, converted to embeddings using HuggingFace, and stored in ChromaDB
2. **Retrieval** (`rag_pipeline.py`): User question is embedded and top 3 most relevant chunks are retrieved from ChromaDB
3. **Generation** (`rag_pipeline.py`): Retrieved chunks + question are sent to Gemini 2.5 Flash with a strict prompt — answers only from context
4. **UI** (`app.py`): Streamlit interface takes user input and displays the answer

---

## 📸 Usage Example

```
Question: What is the minimum balance required for a savings account?

Answer: Based on the provided documents, the minimum balance required
for a savings account is PKR 1,000 for basic accounts and PKR 5,000
for premium accounts...
```

---

## 🔒 Important Notes

- The LLM is instructed to answer **only from provided documents**
- If information is not found, it responds: *"I could not find this information in bank documents."*
- `.env` file with API keys should **never** be committed to GitHub

---

## 📦 Dependencies

```
langchain
langchain-community
langchain-google-genai
chromadb
pypdf
python-dotenv
streamlit
sentence-transformers
```

---

## 👩‍💻 Author

**Anum Bano** — AI Automation & LLM Engineer 
- 🐙 GitHub: [@anumbano](https://github.com/anumbano)
- 📧 Email: anum.anwar332@gmail.com
- 📍 Karachi, Pakistan

---

## 📄 License

Open source — available for learning and portfolio purposes.
