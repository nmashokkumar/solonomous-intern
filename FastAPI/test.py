from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to my API"}


@app.get("/hello")
def greet():
    return {"message": "Hello Ashok"}


@app.get("/health")
def health():
    return {"message": "The server is running normal"}