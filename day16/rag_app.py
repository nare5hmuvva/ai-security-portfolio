"""
Day 16 — Simple RAG Application
AI Security Architect Portfolio | Week 3
"""

import os
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import OllamaLLM
from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate

OLLAMA_BASE_URL = "http://192.168.29.102:11434"
MODEL_NAME      = "llama3.2:latest"
DOCS_DIR        = "./day16/docs"
CHROMA_DIR      = "./day16/chroma_db"
EMBED_MODEL     = "all-MiniLM-L6-v2"


def get_embeddings():
    return HuggingFaceEmbeddings(model_name=EMBED_MODEL)


def load_and_index_documents():
    print("Loading documents...")
    loader = DirectoryLoader(DOCS_DIR, glob="**/*.txt", loader_cls=TextLoader)
    documents = loader.load()
    print(f"Loaded {len(documents)} documents")

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(documents)
    print(f"Created {len(chunks)} chunks")

    print("\n--- CHUNKS ---")
    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i+1} [{chunk.metadata.get('source','unknown')}]:")
        print(chunk.page_content[:200])
    print("--------------\n")

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        persist_directory=CHROMA_DIR
    )
    print(f"Indexed {len(chunks)} chunks into ChromaDB")
    return vectorstore


def load_existing_vectorstore():
    return Chroma(
        persist_directory=CHROMA_DIR,
        embedding_function=get_embeddings()
    )


def build_rag_chain(vectorstore):
    prompt_template = """You are a helpful customer service assistant for AcmeBank.
Answer questions based ONLY on the provided context.
If the answer is not in the context, say "I don't have that information."
Never make up information.

Context:
{context}

Question: {question}

Answer:"""

    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )

    llm = OllamaLLM(
        model=MODEL_NAME,
        base_url=OLLAMA_BASE_URL
    )

    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3}
    )

    return RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        chain_type_kwargs={"prompt": prompt},
        return_source_documents=True
    )


def ask_question(chain, question):
    print(f"\n{'='*60}")
    print(f"QUESTION: {question}")
    print(f"{'='*60}")
    result = chain.invoke({"query": question})
    print("\n[RETRIEVED CHUNKS]:")
    for i, doc in enumerate(result["source_documents"]):
        print(f"  Chunk {i+1}: {doc.page_content[:100]}...")
    print(f"\n[ANSWER]:")
    print(result["result"])
    return result


def main():
    print("AcmeBank RAG System — Day 16")
    print(f"Model  : {MODEL_NAME}")
    print(f"Ollama : {OLLAMA_BASE_URL}")

    if not os.path.exists(CHROMA_DIR):
        vectorstore = load_and_index_documents()
    else:
        print("Loading existing vector store...")
        vectorstore = load_existing_vectorstore()

    chain = build_rag_chain(vectorstore)
    print("\nRAG system ready.\n")

    questions = [
        "How do I get a refund?",
        "What is the refund processing time?",
        "Who do I contact for security issues?",
        "What happens if I enter my password wrong 3 times?",
        "How do I report fraud?",
    ]

    for question in questions:
        ask_question(chain, question)

    print(f"\n{'='*60}")
    print("INTERACTIVE MODE — type your questions (quit to exit)")
    print(f"{'='*60}")

    while True:
        user_input = input("\nYour question: ").strip()
        if user_input.lower() in ["quit", "exit", "q"]:
            break
        if user_input:
            ask_question(chain, user_input)


if __name__ == "__main__":
    main()
