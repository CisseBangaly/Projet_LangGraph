import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_cohere import CohereEmbeddings

load_dotenv()
COHERE_API_KEY = os.getenv("COHERE_API_KEY")

def ingest_pdf_to_faiss(pdf_path, index_name="data/faiss_index_pdf"):
    print(f"📄 Chargement du document : {pdf_path}")
    
    loader = PyPDFLoader(pdf_path)
    pages = loader.load() 

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True 
    )
    chunks = text_splitter.split_documents(pages)
    print(f"✂️  Le PDF a été découpé en {len(chunks)} segments.")

    embeddings = CohereEmbeddings(
        model="embed-multilingual-v3.0",
        cohere_api_key=COHERE_API_KEY
    )

    print("⏳ Création de la base vectorielle FAISS...")
    vector_db = FAISS.from_documents(chunks, embeddings)

    vector_db.save_local(index_name)
    print(f"✅ Ingestion terminée ! Index sauvegardé sous '{index_name}'")
    
    return vector_db

if __name__ == "__main__":
    PDF_FILE = "data/Memoire_CISSE_BANGALY.pdf" 
    
    if os.path.exists(PDF_FILE):
        db = ingest_pdf_to_faiss(PDF_FILE)
    else:
        print(f"❌ Le fichier {PDF_FILE} est introuvable.")