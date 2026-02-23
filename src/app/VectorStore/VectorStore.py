from langchain_classic.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_classic.document_loaders.csv_loader import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings
from app.config import settings

Hugging_Api_key = settings.HUGGING_FACE_API

class VectorStoreBuilder:
    def __init__(self, csv_path:str,persist_dir:str="chroma_db"):
        self.csv_path=csv_path
        self.persist_dir=persist_dir
        self.embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    def builder_add_save_content(self):
        loader = CSVLoader(
            file_path=self.csv_path,
            encoding='utf-8',
            metadata_columns=[]
        )

        data = loader.load()

        splitter = CharacterTextSplitter(chunk_size=1000,chunk_overlap=0)
        texts = splitter.split_documents(data)

        vector_db = Chroma.from_documents(texts,self.embeddings,persist_directory=self.persist_dir)
        vector_db.persist()

    def load_vector_store(self):
        return Chroma(persist_directory=self.persist_dir)
