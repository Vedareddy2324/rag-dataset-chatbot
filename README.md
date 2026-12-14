# 🎓 RAG-Based College FAQ Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that answers college-related questions using a structured FAQ dataset. It uses semantic search to retrieve relevant information and a Large Language Model (LLM) to generate natural-language responses grounded in the retrieved data.

## 🚀 Project Overview

This project demonstrates how Retrieval-Augmented Generation can be used to build a question-answering system over a college FAQ dataset.

Users can ask questions about academic calendars, campus tours, residence facilities, registration, and other college services.

The chatbot retrieves relevant FAQ records and generates answers using the retrieved context. If the requested information is not available, it returns a predefined fallback message.

**Fallback message:**

`I could not find this information in the provided dataset.`

## ✨ Features

- Semantic search using Sentence Transformers.
- FAISS-based vector similarity search.
- Groq LLM integration for answer generation.
- Context-grounded responses.
- Similarity threshold to reject weak matches.
- Exact fallback for unsupported questions.
- Interactive Streamlit chatbot interface.
- Conversation history and Clear Chat button.
- Source FAQ display with similarity scores.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Dataset loading and preprocessing |
| NumPy | Numerical operations |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Embedding model |
| FAISS | Vector database and similarity search |
| Groq API | LLM-powered answer generation |
| GPT-OSS 120B | Language model |
| Streamlit | Web application interface |
| python-dotenv | Environment variable management |

## 📚 Dataset

- **Dataset:** SMU FAQ Dataset
- **Source:** [Hugging Face – SMU FAQ Dataset](https://huggingface.co/datasets/tootooba/SMU_FAQDataset)
- **Records:** 250
- **Columns:** `question`, `answer`
- **Format:** CSV

The dataset contains frequently asked questions and answers related to Saint Mary's University.

## 🏗️ System Architecture

```text
User Question
      |
      v
Text Embedding
(Sentence Transformers)
      |
      v
FAISS Vector Search
      |
      v
Top 3 Relevant FAQs
      |
      v
Similarity Threshold Check
      |
      +---- Weak Match ----> Fallback Message
      |
      v
Groq LLM (GPT-OSS 120B)
      |
      v
Grounded Answer
      |
      v
Streamlit Chat Interface
```

## 📂 Project Structure

```text
rag-dataset-chatbot/
│
├── data/
│   ├── faq_data_cleaned.csv
│   ├── processed_faq.csv
│   ├── documents.jsonl
│   ├── embeddings.npy
│   └── faiss_index.bin
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── document_processor.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── llm.py
│
├── test_reports/
│   └── test_report.md
│
├── app.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## 📸 Application Screenshots

### 1. Chatbot Homepage
![Chatbot Homepage](screenshots/chatbot_home.png)

### 2. Successful FAQ Response
![Successful Response](screenshots/successful_response.png)

### 3. Unsupported Question – Fallback Response
![Fallback Response](screenshots/fallback_response.png)

### 4. Clear Chat Feature
![Clear Chat](screenshots/clear_chat.png)

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Vedareddy2324
cd rag-dataset-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get an API key from [Groq Console](https://console.groq.com/).

Do not upload your `.env` file or expose your API key publicly.

### 5. Prepare the dataset

Place `faq_data_cleaned.csv` inside the `data/` folder.

### 6. Generate documents, embeddings, and the FAISS index

Run these commands from the project root in the following order:

```bash
python src/data_loader.py
python src/preprocessing.py
python src/document_processor.py
python src/embeddings.py
python src/vector_store.py
```

### 7. Launch the chatbot

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

`http://localhost:8501`

## 🧪 Testing

The chatbot was tested using 10 questions, including supported college FAQ questions and unsupported questions.

| Metric | Result |
|---|---:|
| Total test cases | 10 |
| Passed | 10 |
| Failed | 0 |
| Pass percentage | 100% |

See [`test_reports/test_report.md`](test_reports/test_report.md) for the test report.

## 🔒 Responsible Answer Generation

The chatbot uses retrieved FAQ records as context for its LLM. A similarity threshold of 0.50 is used to reject weak retrieval matches before calling the LLM.

Unsupported questions receive the predefined fallback response instead of being answered using unrelated information.

## 🔮 Future Enhancements

- Support PDF and multiple dataset uploads.
- Add more college FAQ datasets.
- Improve retrieval evaluation and threshold calibration.
- Add answer citations and source highlighting.
- Add a chatbot evaluation dashboard.
- Support multiple LLM providers.

## 👩‍💻 Author

**Veda Reddy**
Computer Science Graduate | Python | SQL | Data Analytics | AI/ML | Oracle Fusion Cloud SCM
