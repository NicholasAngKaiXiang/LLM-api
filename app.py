import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))
from pdf_loader import extract_text_from_pdf
from text_splitter import split_text_into_chunks
from embeddings import create_embedding
from vector_store import create_collection, add_chunks_to_collection, search_collection
from rag_chain import generate_answer

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Page settings
st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)

# Custom CSS
st.markdown(
    """
    <style>
    .block-container {
        padding-top: 4rem;
        padding-bottom: 2rem;
    }

    .main-title {
        font-size: 36px;
        font-weight: 700;
        margin-bottom: 0px;
    }

    .subtitle {
        font-size: 16px;
        color: #888888;
        margin-bottom: 20px;
    }

    .section-card {
        padding: 18px;
        border-radius: 14px;
        background-color: #171821;
        border: 1px solid #2d2f3a;
        margin-bottom: 16px;
    }

    .answer-box {
        padding: 20px;
        border-radius: 14px;
        background-color: #111827;
        border: 1px solid #263244;
        margin-top: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Sidebar
with st.sidebar:
    st.title("📚 StudyMate AI")
    st.write("Your personal PDF study assistant.")

    st.divider()

    st.subheader("How it works")
    st.write("1. Upload your PDF")
    st.write("2. Ask a question")
    st.write("3. Get an AI answer")
    st.write("4. Generate notes, quizzes or flashcards")

    st.divider()

    st.subheader("Settings")
    answer_style = st.selectbox(
        "Answer style",
        ["Simple", "Detailed", "Exam-focused", "Bullet points"]
    )

    show_sources = st.checkbox("Show source references", value=True)

# Main heading
st.markdown('<p class="main-title">StudyMate AI</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtitle">Upload a PDF and turn it into summaries, answers, quizzes and flashcards.</p>',
    unsafe_allow_html=True
)

# Main layout
left_col, right_col = st.columns([1, 1])

with left_col:
    st.subheader("1. Upload your PDF")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"],
        help="Upload lecture notes, readings, textbook chapters or study materials."
    )

    if uploaded_file:
        st.success(f"Uploaded: {uploaded_file.name}")

    st.subheader("2. Ask a question")

    question = st.text_area(
        "What would you like to know?",
        placeholder="Example: What are the main points from this lecture?",
        height=130
    )

    action = st.radio(
        "Choose an action",
        ["Answer question", "Summarise PDF", "Generate flashcards", "Generate quiz"],
        horizontal=True
    )

    generate_button = st.button("Generate", type="primary", use_container_width=True)

with right_col:
    st.subheader("Output")

    if generate_button:
        if not uploaded_file:
            st.warning("Please upload a PDF first.")
        elif not question and action == "Answer question":
            st.warning("Please enter a question.")
        else:
            with st.spinner("Processing your request..."):
                # Step 1: Extract text from PDF
                pages = extract_text_from_pdf(uploaded_file)
                
                # Step 2: Split into chunks
                chunks = split_text_into_chunks(pages)
                
                # Step 3: Create vector store and add chunks
                collection = create_collection()
                add_chunks_to_collection(collection, chunks, create_embedding)
                
                # Handle different actions
                if action == "Answer question":
                    results = search_collection(collection, question, create_embedding)
                    answer = generate_answer(question, results, answer_style)
                    
                    st.markdown(
                        f"""
                        <div class="answer-box">
                            <h4>AI response</h4>
                            <p>{answer}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                    
                    if show_sources:
                        st.markdown("### Source references")
                        for doc, metadata in zip(results["documents"][0], results["metadatas"][0]):
                            with st.expander(f"Page {metadata['page']}"):
                                st.write(doc)
                                
                elif action == "Summarise PDF":
                    # Get all chunks for summarization
                    all_text = "\n".join([page["text"] for page in pages])
                    summary_prompt = f"""
                    You are a helpful study assistant. Please summarize the following PDF content in a clear and structured way.
                    Use {answer_style} style.
                    
                    Content:
                    {all_text[:12000]}  # Limit to avoid token limits
                    """
                    response = client.responses.create(
                        model="gpt-4.1-mini",
                        input=summary_prompt
                    )
                    st.markdown(
                        f"""
                        <div class="answer-box">
                            <h4>PDF Summary</h4>
                            <p>{response.output_text}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                    
                elif action == "Generate flashcards":
                    all_text = "\n".join([page["text"] for page in pages])
                    flashcard_prompt = f"""
                    You are a helpful study assistant. Generate 5-10 flashcards from the following PDF content.
                    Format each flashcard as:
                    Q: [question]
                    A: [answer]
                    
                    Content:
                    {all_text[:12000]}
                    """
                    response = client.responses.create(
                        model="gpt-4.1-mini",
                        input=flashcard_prompt
                    )
                    st.markdown(
                        f"""
                        <div class="answer-box">
                            <h4>Flashcards</h4>
                            <p>{response.output_text}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                    
                elif action == "Generate quiz":
                    all_text = "\n".join([page["text"] for page in pages])
                    quiz_prompt = f"""
                    You are a helpful study assistant. Generate a quiz with 5-8 questions from the following PDF content.
                    Include a mix of multiple choice and short answer questions.
                    
                    Content:
                    {all_text[:12000]}
                    """
                    response = client.responses.create(
                        model="gpt-4.1-mini",
                        input=quiz_prompt
                    )
                    st.markdown(
                        f"""
                        <div class="answer-box">
                            <h4>Quiz</h4>
                            <p>{response.output_text}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
    else:
        st.info("Upload a PDF and click Generate to see the output here.")

st.divider()
