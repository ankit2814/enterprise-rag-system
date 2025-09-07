# Advanced RAG System for Enterprise Q&A 🤖

This project is a fully functional Retrieval-Augmented Generation (RAG) system designed for enterprise use. It allows users to ask natural language questions about a private knowledge base and receive accurate, citation-backed answers without hallucinations.


*(**Pro Tip:** Record a short GIF of your app working using a tool like LICEcap or ScreenToGif and upload it here. It's incredibly effective!)*

---

### ## 🚀 Features

- **Accurate Q&A:** Answers questions based on a private set of documents (PDFs, Markdown, etc.).
- **Hallucination Prevention:** Uses a strict prompt template and grounds all answers in the provided source documents.
- **Advanced RAG Pipeline:** Employs a re-ranker model to improve the relevance of retrieved context, leading to more accurate answers.
- **Local & Secure:** Runs a powerful open-source LLM (Mistral 7B) locally, ensuring data privacy. No API keys needed.
- **User-Friendly Interface:** A simple and interactive web UI built with Streamlit.
- **Automated Pipeline:** Includes scripts to automate the process of updating the knowledge base and launching the app.

---

### ## 🛠️ Tech Stack

- **Python**
- **LangChain:** The core framework for orchestrating the RAG pipeline.
- **Mistral 7B (GGUF):** The local Large Language Model for generation.
- **ChromaDB:** The vector database for storing and retrieving document embeddings.
- **Sentence-Transformers:** For creating text embeddings.
- **Flashrank:** The re-ranking model for improving retrieval accuracy.
- **Streamlit:** For the web interface.

---

### ## ⚙️ Setup and Installation

Follow these steps to set up and run the project locally.

**1. Clone the Repository:**
```bash
git clone [https://github.com/YourUsername/enterprise-rag-system.git](https://github.com/YourUsername/enterprise-rag-system.git)
cd enterprise-rag-system
```

**2. Create a Conda Environment:**
```bash
conda create -n rag_project python=3.10 -y
conda activate rag_project
```

**3. Install Dependencies:**
```bash
pip install -r requirements.txt
```

**4. Download the LLM Model:**
Run the setup script to download the 4.4GB Mistral 7B model.
```bash
./setup.sh
```

---

### ## ▶️ How to Run

To run the entire pipeline (update the vector database and launch the Streamlit app), execute the following command:

```bash
./run_pipeline.sh
```

Then, open your web browser to the URL provided by Streamlit (usually `http://localhost:8501`).
