from schemas import QuotationItem, SupplierQuotation


# quo_item = QuotationItem(
#     item_name= "",
#     quantity= 50,
#     unit= "bags",
#     unit_price= 380
# )

# print(quo_item.model_dump())

qoutation = SupplierQuotation(
    supplier_name= "ABC Traders",
    quotation_number= "QT-001",
    quotation_date= "2026-12-23",
    delivery_days= 3,
    items=[
        {"item_name": "Cement", "quantity": 50, "unit": "Bags", "unit_price": 380},
        {"item_name": "steel", "quantity": 3, "unit": "Ton", "unit_price": 25700.50},
        {"item_name": "M-Sand", "quantity": 1.5, "unit": "unit", "unit_price": 6500}
    ]
)


quo_dict = qoutation.model_dump()

missing =[]

for key, value in quo_dict.items():
    if value is None:
        missing.append(key)

print(missing)