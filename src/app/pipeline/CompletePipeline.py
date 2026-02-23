from app.VectorStore.VectorStore import VectorStoreBuilder
from app.AnimeReommender.AnimRecommender import AnimeRecommender
from app.config import settings
from app.common import logger, CustomException

logger = logger.get_logger(__name__)
c_exceptions = CustomException.CustomException
Groq_API_Key = settings.GROQ_API_KEY
Model_name = settings.MODEL_NAME

class CompleteAnimePipeline:
    def __init__(self, presist_dir="chroma_db"):
        try:
            logger.info("Initalizing recomndation pipeline....!!!!")
            vec_builder = VectorStoreBuilder(csv_path='',persist_dir=presist_dir)
            retriver = vec_builder.load_vector_store().as_retriever()
            print(Groq_API_Key,Model_name)

            self.recommender = AnimeRecommender(retriver,Groq_API_Key,Model_name)
            logger.info("Pipline initialized successfully....!!!!")

        except Exception as e:
            error_message = c_exceptions("Failed to initalize the exception", e)
            logger.error(str(error_message))
            raise error_message
        

    def recommend(self,query:str) -> str:
        try:
            logger.info(f"Recived a query {query}")

            recommendation = self.recommender.get_recommendation(query)

            logger.info("Recommender generated successfully....!!!!!")
            return recommendation
        except Exception as e:
            error_message = c_exceptions("Failed to initalize the Recommender", e)
            logger.error(str(error_message))
            raise error_message