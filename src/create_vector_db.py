from langchain.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from ingest_and_chunk import load_documents, split_text

# Define the path for the persistent Chroma database
CHROMA_PATH = "chroma_db"

# Define the embedding model
# We will use a popular and efficient model from Hugging Face.
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

def create_and_save_vector_db():
    """
    Creates a Chroma vector database from the documents and saves it to disk.
    """
    print("Loading documents...")
    documents = load_documents()
    
    print("Splitting documents into chunks...")
    chunks = split_text(documents)
    
    print("Initializing embedding model...")
    # Initialize the HuggingFaceEmbeddings model, specifying to use the GPU
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={'device': 'cuda'}  # Use 'cpu' if you don't have a GPU
    )
    
    print("Creating vector database... This may take a moment.")
    # This is the core step:
    # 1. It takes all the text chunks.
    # 2. It uses the HuggingFaceEmbeddings model to create a vector for each chunk.
    # 3. It stores the chunk and its vector in the Chroma database.
    db = Chroma.from_documents(
        chunks, 
        embeddings, 
        persist_directory=CHROMA_PATH
    )
    
    print(f"Successfully created vector database with {db._collection.count()} entries.")
    print(f"Database saved to: {CHROMA_PATH}")

if __name__ == "__main__":
    create_and_save_vector_db()