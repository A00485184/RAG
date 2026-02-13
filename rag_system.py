
import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Check for API keys
if "OPENAI_API_KEY" not in os.environ:
    print("Error: OPENAI_API_KEY environment variable not set.")
    print("Please set it in your terminal (e.g., $env:OPENAI_API_KEY='sk-...') or create a .env file.")
    # For now, we will exit if not set, as it's critical for RetrievalQA with OpenAI
    # sys.exit(1) # Commented out to allow import without crashing if just checking code

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA

def create_rag_system():
    # 1. Document Loading
    pdf_path = "data\DH-Chapter2.pdf"
    if not os.path.exists(pdf_path):
        print(f"Error: PDF file not found at {pdf_path}")
        return None

    print("Loading document...")
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    # 2. Text Splitting
    print("Splitting text...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    splits = text_splitter.split_documents(documents)

    # 3. Embedding & Storage
    # Using Jina AI embeddings via HuggingFace
    # Note: 'jinaai/jina-embeddings-v2-base-en' is a good model, but might require trust_remote_code=True
    # If the user meant the API, they would typically use JinaEmbeddings from community. 
    # Given 'langchain-huggingface', we assume local execution of the HF model.
    print("Initializing embeddings (this may take a moment to download variables)...")
    embeddings = HuggingFaceEmbeddings(
        model_name="jinaai/jina-embeddings-v2-base-en",
        model_kwargs={'trust_remote_code': True} 
    )

    print("Creating vector store...")
    # Persist directory is optional but good for testing to avoid re-ingesting every time
    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=embeddings,
        collection_name="dh_chapter2"
    )

    # 4. RAG Chain
    print("Setting up RAG chain...")
    
    # Check if using OpenRouter (keys start with sk-or-)
    api_key = os.environ.get("OPENAI_API_KEY", "")
    base_url = None
    if api_key.startswith("sk-or-"):
        print("Detected OpenRouter API key. Using OpenRouter endpoint.")
        base_url = "https://openrouter.ai/api/v1"
        
    llm = ChatOpenAI(
        model="gpt-3.5-turbo", 
        temperature=0,
        base_url=base_url
    )
    
    # "Use RetrievalQA to connect a retriever... to an OpenAI GPT model"
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever(),
        return_source_documents=True  # Required for the bonus citation feature
    )
    
    return qa_chain

def run_query(qa_chain, query):
    if qa_chain is None:
        return "System not initialized."
        
    try:
        result = qa_chain.invoke({"query": query})
        answer = result["result"]
        source_docs = result["source_documents"]
        
        # Check if the answer suggests "I don't know" or similar, 
        # though RetrievalQA often tries its best. 
        # We can also check if source_docs is empty/irrelevant if strictly configured.
        
        output = f"Question: {query}\n"
        output += f"Answer: {answer}\n"
        
        # Bonus: Citations
        if source_docs:
            output += "\nCitations:\n"
            for i, doc in enumerate(source_docs):
                page = doc.metadata.get('page', 'Unknown')
                source = doc.metadata.get('source', 'Unknown')
                # Show first few chars of content to identify chunk
                content_preview = doc.page_content[:100].replace('\n', ' ')
                output += f"[{i+1}] Page {page} of {source}: \"{content_preview}...\"\n"
        else:
            output += "\n(No sources found)\n"
            
        return output
    except Exception as e:
        return f"An error occurred: {str(e)}"

def automated_testing(qa_chain):
    print("\n--- Running Automated Testing ---")
    queries = [
        "What is Crosswalk guards?",
        "What to do if moving through an intersection with a green signal?",
        "What to do when approached by an emergency vehicle?"
    ]
    
    results = []
    for q in queries:
        print(f"Testing: {q}")
        res = run_query(qa_chain, q)
        results.append(res)
        results.append("-" * 40)
        
    output_path = "output/results.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(results))
    print(f"Results saved to {output_path}")

def main():
    qa_chain = create_rag_system()
    if not qa_chain:
        print("System initialization failed. Please check the errors above.")
        return

    if len(sys.argv) > 1:
        # Command line argument mode
        query = " ".join(sys.argv[1:])
        print(run_query(qa_chain, query))
    else:
        # Interactive mode + Auto-test option
        print("RAG System Initialized.")
        
        # Run automated tests automatically as per requirement "Include a function that automatically runs these 3 specific queries"
        # The prompt implies the script should run these, but also accept user input.
        # I'll add a specific trigger or just run it before entering the loop.
        # "The script should accept user questions via command line input... Include a function that automatically runs..."
        # I will run the auto-tests first, then enter interactive loop if no args provided.
        
        automated_testing(qa_chain)
        
        while True:
            try:
                user_input = input("\nEnter a question (or 'q' to quit): ")
                if user_input.lower() in ['q', 'quit', 'exit']:
                    break
                print(run_query(qa_chain, user_input))
            except KeyboardInterrupt:
                break

if __name__ == "__main__":
    main()
