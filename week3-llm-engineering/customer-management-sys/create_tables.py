from database import engine
from models import Base, Customer

Base.metadata.create_all(bind=engine)
