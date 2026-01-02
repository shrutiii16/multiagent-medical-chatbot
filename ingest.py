from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from app.core.models import embeddings
from app.core.config import VECTORSTORE_PATH

PDF_PATHS = {
    "cardiology": "data/cardiology.pdf",
    "pediatrics": "data/pediatrics.pdf",
    "dermatology": "data/dermatology.pdf",
}

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

for domain, path in PDF_PATHS.items():
    print(f"\n📄 Processing {domain.upper()} PDF")

    loader = PyPDFLoader(path)
    pages = loader.load()

    print(f"Total pages loaded: {len(pages)}")

    texts = text_splitter.split_documents(pages)

    print(f"Total chunks created: {len(texts)}")
    print("Sample chunk:\n", texts[0].page_content[:300])

    db = FAISS.from_documents(texts, embeddings)
    db.save_local(f"{VECTORSTORE_PATH}/{domain}")

    print(f"✅ FAISS index saved for {domain}")
