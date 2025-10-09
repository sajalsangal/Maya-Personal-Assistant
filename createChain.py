from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI
import os

class CreateChain:
    def __init__(self, model_name, temperature, max_output_tokens):
        self.__model_name = model_name
        self.__temperature = temperature
        self.__max_output_tokens = max_output_tokens

    def format_docs(self, retrieved_docs) -> str:
        out = []
        for doc in retrieved_docs:
            meta = doc.metadata or {}
            src = meta.get("source", "Unknown")
            page = meta.get("page", None)
            tag = f"[source : {os.path.basename(src)}" + (f" , page : {page}]" if page is not None else "]")
            out.append(f"{tag} \n {doc.page_content}")
        return "\n\n".join(out)

    def get_chain(self, retriever, temperature : float = 0.3, max_output_tokens : int = 2048):
    
        prompt = ChatPromptTemplate.from_messages([
            ("system", os.getenv("SYSTEM_SAFETY")), #Add System Prompt in .env
            ("human", "Question : {question}\n\n Context: {context}\n")
        ])

        llm = ChatGoogleGenerativeAI(
            model= self.__model_name,
            temperature = self.__temperature,
            max_output_tokens = self.__max_output_tokens
        )

        chain = (
            {
                "context" : retriever | (lambda retrieved_docs : self.format_docs(retrieved_docs)),
                "question" : RunnablePassthrough()
            }
            | prompt
            | llm
            | StrOutputParser()

        )

        return chain
    