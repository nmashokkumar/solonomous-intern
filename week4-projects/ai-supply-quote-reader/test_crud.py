from database import SessionLocal
from crud import get_or_create_supplier

with SessionLocal() as session:
    supplier = get_or_create_supplier(
        session, "ABC Building Materials"
    )

    session.commit()

    print(supplier.supplier_id)
    print(supplier.supplier_name)