from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
from uuid import uuid4
from preprocess import get_dataset

df = get_dataset()
embeddings = OllamaEmbeddings(model = "mxbai-embed-large")

db_location = "./chroma_langchain_db"
add_documents = not os.path.exists(db_location)

if add_documents:
    documents = []
    ids = []

    for _, row in df.iterrows():
        id = str(uuid4())
        document = Document(
            page_content = row["location"] + " " + row["Review"],
            metadata = {"rating": row["Rating"], "date": row["Date"]},
            id = id
        )
        ids.append(id)
        documents.append(document)

vector_store = Chroma(
    collection_name="starbucks_reviews",
    persist_directory=db_location,
    embedding_function=embeddings
)

if add_documents:
    vector_store.add_documents(documents = documents, ids = ids)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 5}
)

# chroma_collection = vector_store._collection
# print(chroma_collection.count())