from sqlalchemy import select
from database import engine
from sqlalchemy.orm import Session
from models import Customer

with Session(engine) as session:

    stmt = select(Customer).order_by(Customer.id.desc())

    customers = session.scalars(stmt).all()

    for customer in customers:
        print(customer.id, customer.name, customer.email)