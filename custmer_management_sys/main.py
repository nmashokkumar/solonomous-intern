from fastapi import FastAPI
from sqlalchemy.orm import Session

from models import Customer
from schemas import CustomerCreate
from database import engine

app = FastAPI()

@app.post("/customers", status_code=201)
def create_customer(data: CustomerCreate):
    with Session(engine) as session:

        customer = Customer(
            name = data.name,
            email = data.email
        )

        session.add(customer)
        session.commit()
        session.refresh(customer)

        return{
            "id": customer.id,
            "name": customer.name,
            "email": customer.email
        }
