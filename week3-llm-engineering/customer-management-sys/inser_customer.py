from sqlalchemy.orm import Session
from database import engine
from models import Customer

with Session(engine) as session:

    customer = Customer(
        name = "Ashok Kumar",
        email = "nashokkumar1402@gmail.com" 
    )

    session.add(customer)   
    session.commit() 

    print("cust crt sucessfully")


# with Session(engine) as session:

#     customer = Customer(
#         name="Raj",
#         email="raj@example.com"
#     )

#     session.add(customer)

#     print("Before flush:", customer.id)

#     session.flush()

#     print("After flush:", customer.id)

#     session.rollback()