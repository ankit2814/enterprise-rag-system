# src/query_data.py (Fully Updated Version)

from langchain_community.vectorstores import Chroma # Updated import
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import CTransformers
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA

# Constants
CHROMA_PATH = "chroma_db"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
MODEL_PATH = "models/mistral-7b-instruct-v0.2.Q4_K_M.gguf"

# Custom prompt template
custom_prompt_template = """Use the following pieces of information to answer the user's question.
If you don't know the answer, just say that you don't know, don't try to make up an answer.

Context: {context}
Question: {question}

Only return the helpful answer below and nothing else.
Helpful answer:
"""

def setup_qa_chain():
    # Load embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={'device': 'cuda'}
    )
    
    # Load vector database
    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)
    
    # Load LLM
    llm = CTransformers(
        model=MODEL_PATH,
        model_type='mistral',
        # THIS IS THE KEY FIX: Added 'context_length'
        config={'context_length': 4096, 'max_new_tokens': 256, 'temperature': 0.01, 'gpu_layers': 50}
    )
    
    # Create prompt
    prompt = PromptTemplate(template=custom_prompt_template, input_variables=['context', 'question'])
    
    # Create QA chain
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type='stuff',
        retriever=db.as_retriever(search_kwargs={'k': 2}),
        return_source_documents=True,
        chain_type_kwargs={'prompt': prompt}
    )
    return qa_chain

if __name__ == "__main__":
    qa_chain = setup_qa_chain()
    
    print("RAG system is ready. Ask your questions. (Type 'exit' to quit)")
    
    while True:
        query = input("> ")
        if query.lower() == 'exit':
            break
        
        # Use invoke instead of the old __call__ method
        result = qa_chain.invoke({"query": query})
        
        print("\nAnswer:", result["result"])
        
        print("\nSources:")
        for source in result["source_documents"]:
            print(f"- {source.metadata['source']}")
        print("-" * 20)