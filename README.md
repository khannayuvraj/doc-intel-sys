# Enterprise Document Intelligence System

A scalable Document Intelligence platform that converts unstructured documents (images, PDFs) into structured insights using OCR, Computer Vision, and LLM-based NLP.

## Key Features
- Advanced OCR pipeline with preprocessing
- Layout and structure analysis
- LLM-based entity extraction and summarization
- Embedding-based semantic search
- Modular, config-driven architecture
- Optional FastAPI backend

## Architecture
Document → Vision → OCR → LLM → JSON → Vector Index

## Tech Stack
Python, OpenCV, Tesseract/EasyOCR, OpenAI/HuggingFace, FAISS/Pinecone, FastAPI

## Run
pip install -r requirements.txt
python src/main.py
