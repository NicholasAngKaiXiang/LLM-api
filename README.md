# StudyMate AI 📚

An LLM-powered study assistant that lets you chat with your PDFs, generate summaries, flashcards, and quizzes. Built with OpenAI, ChromaDB, and Streamlit.

## Features

- **Chat with PDF**: Ask questions about your uploaded document and get AI-powered answers
- **Summarization**: Generate clear summaries of your PDFs
- **Flashcards**: Create study flashcards from your content
- **Quizzes**: Generate quizzes to test your knowledge
- **Source References**: See exactly which pages the answers come from

## Tech Stack

- **Frontend**: Streamlit
- **LLM**: OpenAI GPT-4.1-mini
- **Embeddings**: OpenAI text-embedding-3-small
- **Vector Database**: ChromaDB
- **PDF Processing**: PyPDF

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your environment variables:
   - Copy `.env` file
   - Replace `YourApiKey` with your actual OpenAI API key

## Usage

Run the app:
```bash
streamlit run app.py
```

Then:
1. Upload your PDF file
2. Choose an action (Answer question, Summarise PDF, Generate flashcards, Generate quiz)
3. Click Generate and see the results!

## Project Structure

```
LLM-Project1/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Dependencies
├── .env                   # Environment variables
└── src/
    ├── pdf_loader.py      # PDF text extraction
    ├── text_splitter.py   # Text chunking
    ├── embeddings.py      # Embedding generation
    ├── vector_store.py    # Vector database operations
    └── rag_chain.py       # RAG logic and answer generation
```

## How It Works

1. **Extract Text**: Load and extract text from your PDF
2. **Split Text**: Break text into smaller chunks for processing
3. **Create Embeddings**: Convert chunks to numerical embeddings
4. **Store Vectors**: Save embeddings in ChromaDB
5. **Retrieve Relevant Chunks**: Find chunks related to your question
6. **Generate Answer**: Use GPT to answer using retrieved context

## License

MIT
