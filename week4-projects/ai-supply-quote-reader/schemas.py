from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import date


class QuotationItem(BaseModel):
    item_name: str | None = Field(default=None, min_length=1)
    quantity: Decimal | None = Field(default=None, gt=0)
    unit: str | None = Field(default=None, min_length=1)
    unit_price: Decimal | None = Field(default=None, ge=0)


class SupplierQuotation(BaseModel):
    supplier_name: str | None = Field(default=None, min_length=1)
    quotation_number: str | None = Field(default=None, min_length=1)
    quotation_date: date | None = None
    delivery_days: int | None = Field(default=None, ge=0)
    items: list[QuotationItem] = Field(default_factory=list)