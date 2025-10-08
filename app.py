import os
import numpy as np
from dotenv import load_dotenv

import google.generativeai as genai

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI

#Load your environment variables
load_dotenv()

#print(os.environ["GOOGLE_API_KEY"]) 
# genai.configure(api_key= os.environ["GOOGLE_API_KEY"]) Place Gemini Api key inside .env
#model = genai.GenerativeModel("gemini-2.5-flash")

#test prompt
# prompt = "How to be good at dsa?"
# response = model.generate_content(
#     prompt,
#     generation_config = {
#         "temperature" : 0.3,
#         "top_k" : 10,
#         "top_p" : 0.9,
#         "max_output_tokens" : 2048
#     }
# )

# if response:
#     print(response.text)

GEMINI_MODEL = "gemini-2.5-flash-lite" 
temperature = 0.3
top_k = 3 
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
STORAGE_DIR = "./faiss_storage"
LOG_FILE = "./qa_session.jsonl"

#Path of training data modules
paths = ["./training_data/career_path.txt", "./training_data/prompt_tips.txt"]

def load_document(paths : list) -> list:
    docs = []
    #Loads our training data in a list for chunking and embedding
    for doc in paths:
        if doc.lower().endswith(".pdf"):
            docs.extend(PyPDFLoader(doc).load())
        else:
            docs.extend(TextLoader(doc).load())
    return docs

docs = load_document(paths)
# print(len(docs)) testing if docs loaded successfully

#Object for textSplitter
splitter = RecursiveCharacterTextSplitter(chunk_size = 800, chunk_overlap = 120)
chunks = splitter.split_documents(docs)

#Object for embedding
embedding = HuggingFaceEmbeddings(model_name= EMBEDDING_MODEL)

#Create vector embedding and store index
vectorstore = FAISS.from_documents(chunks, embedding= embedding)
vectorstore.save_local(STORAGE_DIR)
print("Built and saved new Faiss index")

#Convert vectorstore to retriever object
retriever = vectorstore.as_retriever(search_kwards= {"k" : top_k})

print(retriever)



