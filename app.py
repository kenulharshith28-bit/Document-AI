import os

import streamlit as st
from utils.chunker import chunk_text
from utils.pdf_reader import extract_text_from_pdf
from utils.embeddings import store_chunks

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

st.set_page_config(page_title="Local Document AI", layout="wide")
st.title("Local Document AI")
st.write("Upload a PDF and test text extraction.")

uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file is not None:
    file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("PDF uploaded successfully.")

    text = extract_text_from_pdf(file_path)

    st.subheader("Extracted Text Preview")
    st.text_area("PDF Content", text[:5000], height=300)

    chunks = chunk_text(text)

    st.subheader("Chunk Info")
    st.write(f"Total chunks created: {len(chunks)}")

    if chunks:
        st.subheader("First Chunk Preview")
        st.text_area("Chunk 1", chunks[0], height=200)
