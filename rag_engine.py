import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

DB_DIRECTORY = "./chroma_db"
KB_DIRECTORY = "./knowledge_base"

def initialize_vector_store():
    """Initializes and builds the Chroma vector database from the knowledge base."""
    if not os.path.exists(KB_DIRECTORY):
        os.makedirs(KB_DIRECTORY)

    # Load documents from knowledge base
    loader = DirectoryLoader(KB_DIRECTORY, glob="**/*.md", loader_cls=TextLoader)
    documents = loader.load()

    if not documents:
        # Create a fallback doc if empty
        with open(os.path.join(KB_DIRECTORY, "welcome.md"), "w") as f:
            f.write("# Verilog GPT Knowledge Base\nWelcome to Verilog-GPT, your HDL design assistant.")
        loader = DirectoryLoader(KB_DIRECTORY, glob="**/*.md", loader_cls=TextLoader)
        documents = loader.load()

    # Split documents into chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = text_splitter.split_documents(documents)

    # Use open-source HuggingFace embeddings (free, runs locally without API key)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # Create Chroma vector store
    vectorstore = Chroma.from_documents(docs, embeddings, persist_directory=DB_DIRECTORY)
    return vectorstore

def get_retriever():
    """Returns the vector store retriever for querying."""
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    if os.path.exists(DB_DIRECTORY):
        vectorstore = Chroma(persist_directory=DB_DIRECTORY, embedding_function=embeddings)
    else:
        vectorstore = initialize_vector_store()
    return vectorstore.as_retriever(search_kwargs={"k": 2})

if __name__ == "__main__":
    print("Initializing Vector Database...")
    initialize_vector_store()
    print("Vector Database successfully initialized and persisted!")
