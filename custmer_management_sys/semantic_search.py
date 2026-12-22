from sentence_transformers import SentenceTransformer
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from models import Document

model = SentenceTransformer("all-MiniLM-L6-v2")

query = input("Enter your question: ")

query_vector = model.encode(query).tolist()

with Session(engine) as session:

    distance = Document.embedding.cosine_distance(query_vector)

stmt = select(
    Document.content,
    (1 - distance).label("similarity")
).order_by(distance).limit(3)

results = session.execute(stmt).all()

for content, similarity in results:
    print(f"{content}: {similarity:.4f}")