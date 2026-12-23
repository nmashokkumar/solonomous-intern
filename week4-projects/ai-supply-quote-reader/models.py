from __future__ import annotations
from database import Base
from sqlalchemy import String, Integer, ForeignKey, Date, Text, TIMESTAMP, DECIMAL, func, UniqueConstraint, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import JSONB
from datetime import date, datetime
from decimal import Decimal

class Supplier(Base):
    __tablename__ = "suppliers"

    supplier_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    supplier_name: Mapped[str] = mapped_column(String(200), nullable=False)

    quotations: Mapped[list[Quotation]] = relationship(
        back_populates="supplier"
    )


class Quotation(Base):
    __tablename__ = "quotations"
    __table_args__ =(
        UniqueConstraint(
            "supplier_id",
            "quotation_number",
            name="uq_supplier_quotation"
        ),
        CheckConstraint("delivery_days>=0", name="ck_delviery_days_non_negative"),
        CheckConstraint("review_status IN  ('complete', 'needs_review')", name="ck_review_status_valid"),
    )

    quotation_id : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    supplier_id : Mapped[int | None] = mapped_column(ForeignKey("suppliers.supplier_id"), nullable=True)
    quotation_number: Mapped[str| None] = mapped_column(String(25), nullable= True)
    quotation_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    delivery_days : Mapped[int| None] = mapped_column(Integer, nullable=True)
    raw_text: Mapped[str] = mapped_column(Text, nullable=False)
    review_status: Mapped[str] = mapped_column(String(50))
    missing_fields: Mapped[list[str]] = mapped_column(JSONB, nullable=False, default=list)
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP(timezone=True), server_default=func.now(), nullable= False)

    supplier: Mapped[Supplier | None] = relationship(
        back_populates="quotations"
    )

    items: Mapped[list[QuotationItem]] = relationship(
    back_populates="quotation"
    )

    


class QuotationItem(Base):
    __tablename__ = "quotation_items"
    __table_args__=(
        CheckConstraint("quantity>0", name="ck_quantity_postive"),
        CheckConstraint("unit_price>=0", name="ck_unit_price_non_negative"),
    )

    quotation_item_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    quotation_id: Mapped[int] = mapped_column(ForeignKey("quotations.quotation_id"))
    item_name: Mapped[str| None] = mapped_column(String(100), nullable=True)
    quantity: Mapped[Decimal| None] = mapped_column(DECIMAL(14,3), nullable=True)
    unit: Mapped[str| None] = mapped_column(String(100), nullable=True)
    unit_price: Mapped[Decimal| None] = mapped_column(DECIMAL(14,2), nullable=True)

    quotation: Mapped[Quotation] = relationship(
    back_populates="items"
    )


    
    


