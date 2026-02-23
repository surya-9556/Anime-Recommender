import streamlit as st
from app.pipeline.CompletePipeline import CompleteAnimePipeline
from dotenv import load_dotenv

st.set_page_config(page_title='Anime Recommender', layout="wide")

load_dotenv()

@st.cache_resource()
def init_pipeline():
    return CompleteAnimePipeline()

pipe = init_pipeline()

st.title("Anime recommender System")
query = st.text_input("Enter your anime preferences eq.: Light harted anime with school settings....")
if query:
    with st.spinner('fetching recommendations as per your request.......'):
        resp = pipe.recommend(query)
        st.markdown("#### rec")
        st.write(resp)
# if __name__ == "__main__":
#     main()
