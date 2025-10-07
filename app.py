import streamlit as st
import google.generativeai as genai

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="Gemini RAG App", page_icon="🤖", layout="centered")

# -------------------------------
# CUSTOM CSS STYLING
# -------------------------------
st.markdown("""
    <style>
    /* Global background and font */
    body {
        background: linear-gradient(135deg, #1b1f3a, #232946);
        color: #eaeaea;
        font-family: 'Segoe UI', sans-serif;
    }

    /* Main title */
    .stApp h1 {
        text-align: center;
        color: #00bfff;
        font-size: 2.2rem;
        font-weight: 700;
        text-shadow: 0px 0px 10px rgba(0, 191, 255, 0.6);
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #1e223f !important;
        color: #f5f5f5;
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Buttons */
    div.stButton > button {
        background: linear-gradient(90deg, #0072ff, #00c6ff);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 1.2rem;
        font-size: 1rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0px 4px 10px rgba(0, 191, 255, 0.3);
    }
    div.stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0px 6px 15px rgba(0, 191, 255, 0.5);
    }

    /* Text area */
    textarea {
        background-color: #2a2f4d !important;
        color: #eaeaea !important;
        border-radius: 10px !important;
        border: 1px solid #444 !important;
    }

    /* Info and success messages */
    .stAlert {
        border-radius: 10px !important;
        padding: 1rem !important;
    }

    /* Markdown text */
    .stMarkdown {
        background-color: #2a2f4d;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0px 0px 10px rgba(0, 191, 255, 0.1);
        margin-top: 1rem;
    }

    /* Footer */
    footer, .stMarkdown small, .stCaption {
        text-align: center;
        color: #aaa !important;
        font-size: 0.85rem;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------------------
# TITLE
# -------------------------------
st.title("🤖 Prompt Engineering using Gemini")

# -------------------------------
# GEMINI API KEY
# -------------------------------
api_key = st.text_input("🔑 Enter your Gemini API Key", type="password")

if api_key:
    genai.configure(api_key=api_key)

    # Dummy retriever for demonstration
    def retriever_info(query):
        return ""

    # -------------------------------
    # ADVANCED PARAMETERS IN SIDEBAR
    # -------------------------------
    st.sidebar.header("⚙️ Generation Parameters")

    model_name = st.sidebar.selectbox(
        "Select Model",
        ["gemini-2.0-flash", "gemini-pro", "gemini-1.5-flash", "gemini-1.5-pro"],
        index=0
    )

    temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.7, 0.1)
    top_p = st.sidebar.slider("Top-p", 0.0, 1.0, 1.0, 0.05)
    top_k = st.sidebar.slider("Top-k", 1, 100, 40, 1)
    max_output_tokens = st.sidebar.slider("Max Output Tokens", 50, 2048, 200, 50)
    frequency_penalty = st.sidebar.slider("Frequency Penalty", 0.0, 2.0, 0.0, 0.1)
    presence_penalty = st.sidebar.slider("Presence Penalty", 0.0, 2.0, 0.0, 0.1)
    stop_sequences = st.sidebar.text_input("Stop Sequences (comma-separated)", "End")

    # -------------------------------
    # RAG FUNCTION
    # -------------------------------
    def rag_query(query):
        retrieved_info = retriever_info(query)
        augmented_prompt = f"User query: {query}\nRetrieved info: {retrieved_info}\n\nAnswer in detail:"

        model = genai.GenerativeModel(model_name)

        generation_config = {
            "temperature": temperature,
            "top_p": top_p,
            "top_k": top_k,
            "max_output_tokens": max_output_tokens,
            "frequency_penalty": frequency_penalty,
            "presence_penalty": presence_penalty,
            "stop_sequences": [s.strip() for s in stop_sequences.split(",") if s.strip()],
        }

        response = model.generate_content(augmented_prompt, generation_config=generation_config)
        return response.text.strip()

    # -------------------------------
    # MAIN QUERY INPUT
    # -------------------------------
    query = st.text_area("💬 Ask a question:", "Tell me about Elon Musk")

    if st.button("🔍 Generate Response"):
        if not query.strip():
            st.warning("Please enter a query first.")
        else:
            with st.spinner("Generating response..."):
                try:
                    answer = rag_query(query)
                    st.success("✅ Response Generated!")
                    st.markdown(f"**Answer:**\n\n{answer}")
                except Exception as e:
                    st.error(f"Error: {e}")
else:
    st.info("Please enter your Gemini API key to start.")

# -------------------------------
# FOOTER
# -------------------------------
st.markdown("---")
st.caption("Built by Abhinay 😁 using Streamlit + Google Gemini API")
