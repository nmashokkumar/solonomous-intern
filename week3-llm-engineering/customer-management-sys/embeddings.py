from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

sentence = "fresh organic apples"

embedding = model.encode(sentence)


print(embedding)
print(embedding.shape)
print(embedding.dtype)