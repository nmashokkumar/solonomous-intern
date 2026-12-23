from sqlalchemy import select
from models import Supplier
from sqlalchemy.orm import Session
from schemas import SupplierQuotation
from models import Quotation, QuotationItem

def get_or_create_supplier(session: Session,supplier_name: str | None):

    if supplier_name is None:
            return None
    
    statement = select(Supplier).where(Supplier.supplier_name == supplier_name)
    result = session.scalars(statement).first()


    if result is not None:
        return result

    supplier = Supplier(supplier_name = supplier_name)

    session.add(supplier)
    session.flush()

    return supplier


def create_quotation(
    session: Session,
    quotation_data: SupplierQuotation,
    raw_text: str,
    missing_fields: list[str]
):

    supplier = get_or_create_supplier(
        session,
        quotation_data.supplier_name
)

    if missing_fields or not quotation_data.items:
        status = "needs_review"
    else:
        status = "complete"

    quotation = Quotation(
        supplier_id=supplier.supplier_id if supplier is not None else None,
        quotation_number=quotation_data.quotation_number,
        quotation_date=quotation_data.quotation_date,
        delivery_days=quotation_data.delivery_days,
        raw_text=raw_text,
        review_status=status,
        missing_fields=missing_fields
    )


    session.add(quotation)
    session.flush()

    

    for item in quotation_data.items:
        quotation_item = QuotationItem(
            quotation_id = quotation.quotation_id,
            item_name = item.item_name,
            quantity = item.quantity,
            unit = item.unit,
            unit_price = item.unit_price
            
        )

        session.add(quotation_item)

    return quotation
         



        
    

     


   

