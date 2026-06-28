import os

from langchain_community.document_loaders import TextLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_chroma import Chroma


embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def build_db():

    docs = []

    files = [
        "docs/company_policy.txt",
        "docs/pricing_guide.txt",
        "docs/technical_manual.txt",
        "docs/faq.txt"
    ]

    for file in files:

        if os.path.exists(file):

            loader = TextLoader(file)

            docs.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(docs)

    db = Chroma.from_documents(
        chunks,
        embedding,
        persist_directory="./vectorstore"
    )

    return db


db = build_db()


def retrieve(query):

    docs = db.similarity_search(query, k=2)

    return [doc.page_content for doc in docs]