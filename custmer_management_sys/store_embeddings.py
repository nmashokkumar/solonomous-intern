from sentence_transformers import SentenceTransformer
from sqlalchemy.orm import Session
from database import engine
from models import Document

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    "Fresh apples are rich in fiber",
    "Mangoes are sweet tropical fruits",
    "Bananas contain potassium",
    "Laptops are portable computers",
    "Smartphones support mobile applications"
]

with Session(engine) as session:

    for content in documents:

        vector = model.encode(content)

        document = Document(
            content=content,
            embedding=vector.tolist()
        )

        session.add(document)

    session.commit()

print("Embeddings stored successfully")