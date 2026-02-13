# Simple RAG (Retrieval-Augmented Generation) System

A Python-based Retrieval-Augmented Generation (RAG) system that uses LangChain, ChromaDB, and OpenAI to answer questions based on a provided PDF document. This project specifically demonstrates querying content from a Nova Scotia Driver's Handbook excerpt.

## 🌟 Features

- **Document Ingestion**: Loads and processes PDF documents using `PyPDFLoader`.
- **Intelligent Text Splitting**: Uses `RecursiveCharacterTextSplitter` to chunk text for optimal retrieval.
- **Vector Storage**: Stores embeddings in a local `ChromaDB` vector store for fast similarity search.
- **High-Quality Embeddings**: Utilizes Hugging Face embeddings (`jinaai/jina-embeddings-v2-base-en`).
- **OpenAI Integration**: Powers the answering engine with `gpt-3.5-turbo`.
- **OpenRouter Support**: Automatically detects and configures OpenRouter endpoints if an `sk-or-` key is used.
- **Source Citations**: Every answer includes specific page numbers and content previews from the source document.
- **Automated Testing**: Runs a built-in test suite on startup to verify system health.
- **Interactive CLI**: Provides a continuous loop for user queries.

## 📋 Prerequisites

- Python 3.10 or higher
- An OpenAI API Key (or OpenRouter API Key)

## 🚀 Installation & Setup

1.  **Clone the repository** (if applicable) or navigate to the project directory.

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # macOS/Linux
    source .venv/bin/activate
    ```

3.  **Install Dependencies**:
    The project uses `pyproject.toml` for dependency management.
    ```bash
    pip install .
    ```
    *Alternatively, you can manually install the required packages:*
    ```bash
    pip install langchain langchain-community langchain-huggingface langchain-openai langchain-chroma chromadb pypdf python-dotenv reportlab
    ```

4.  **Configure Environment Variables**:
    Create a `.env` file in the root directory and add your API key:
    ```env
    OPENAI_API_KEY=your_api_key_here
    ```
    *Note: If your key starts with `sk-or-`, the system will automatically use the OpenRouter API endpoint.*

## 🏃 Usage

### 1. Generate Sample Data
Before running the system, generate the sample PDF document (Nova Scotia Driver's Handbook excerpt):
```bash
python create_pdf.py
```
This will create `data/DH-Chapter2.pdf`.

### 2. Run the RAG System
Execute the main script:
```bash
python rag_system.py
```

### The system will perform the following steps:
1.  **Initialize**: Load the PDF, split text, download embeddings, and build the vector store.
2.  **Automated Testing**: Run 3 predefined queries to verify functionality and save results to `output/results.txt`.
3.  **Interactive Mode**: Enter a loop where you can type your own questions.

**Example Queries:**
- "What should I do at a flashing green light?"
- "How do I handle emergency vehicles?"
- "What are the rules for crosswalk guards?"

## 📂 Project Structure

```
├── data/               # Directory for input PDF documents
│   └── DH-Chapter2.pdf # Generated sample PDF
├── output/             # Directory for test results
│   └── results.txt     # Output from automated testing
├── .env                # Environment variables (API keys)
├── create_pdf.py       # Utility script to generate sample PDF data
├── pyproject.toml      # Project configuration and dependencies
├── rag_system.py       # Main RAG implementation script
└── README.md           # Project documentation
```

## 🧠 How It Works

1.  **Loading**: The system loads the PDF from the `data/` directory.
2.  **Splitting**: The text is split into chunks of 1000 characters with a 200-character overlap to maintain context.
3.  **Embedding**: Each chunk is converted into a vector embedding using the `jinaai/jina-embeddings-v2-base-en` model from Hugging Face.
4.  **Retrieval**: When you ask a question, the system finds the most relevant chunks in the vector store.
5.  **Generation**: The relevant chunks are sent to the OpenAI LLM along with your question. The LLM generates an answer based *only* on those chunks.
6.  **Citation**: The system returns the answer along with the specific source chunks used.

## 🔧 Troubleshooting

-   **"PDF file not found"**: Ensure you ran `python create_pdf.py` first.
-   **"OPENAI_API_KEY environment variable not set"**: Make sure you created the `.env` file and it contains your key.
-   **Embedding Download Issues**: The first run might take a moment to download the Hugging Face model. Ensure you have an internet connection.
