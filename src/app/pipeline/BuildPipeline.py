from app.DataLoader.data_loader import AnimeDataLoader
from app.VectorStore.VectorStore import VectorStoreBuilder
from dotenv import load_dotenv
from app.common import logger, CustomException

logger = logger.get_logger(__name__)
c_exceptions = CustomException.CustomException

def main_pipeline():
    try:
        logger.info("Starting to build pipeline....!!!")

        loader = AnimeDataLoader("data/anime_with_synopsis.csv", "data/anime_updated.csv")

        processed_csv = loader.load_and_process()

        logger.info('Successfully loaded the processed data....!!!!')

        vec_builder = VectorStoreBuilder(processed_csv)
        vec_builder.builder_add_save_content()

        logger.info("Vector store builder built successfully...!!!!")

        logger.info("Pipeline built successfully...!!!!")
    except Exception as e:
        error_message = c_exceptions("Failed to initalize and create the pipeline", e)
        logger.error(str(error_message))
        return None