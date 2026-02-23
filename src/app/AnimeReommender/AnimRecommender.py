from langchain_classic.chains.retrieval_qa.base import RetrievalQA
from langchain_groq import ChatGroq
from app.PromptTemplate.PromptTemplate import prompt_template

class AnimeRecommender:
    def __init__(self, retriver, api_key:str, model_name:str):
        self.llm = ChatGroq(api_key=api_key,model=model_name,temperature=0)
        self.promt = prompt_template()

        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=retriver,
            return_source_documents=True,
            chain_type_kwargs={"prompt":self.promt}
        )

    def get_recommendation(self,user_query:str):
        result = self.qa_chain({"query":user_query})
        return result['result']