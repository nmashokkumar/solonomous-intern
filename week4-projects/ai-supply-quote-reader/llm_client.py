import os 
from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
from schemas import SupplierQuotation
from pydantic import ValidationError
from database import SessionLocal
from crud import create_quotation 
load_dotenv()

instructions = Path(r"prompts/extraction_v1.md").read_text(encoding="utf-8")
quotation = Path("quote_incomplete.txt").read_text(encoding="utf-8")

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_BASE_URL")
)

response = client.chat.completions.create(
    model=os.getenv("GROQ_MODEL"),
    reasoning_effort="low",
    response_format={
    "type": "json_schema",
    "json_schema": {
        "name": "quotation_extraction",
        "strict": False,
        "schema": SupplierQuotation.model_json_schema()
        }
    },

    messages=[
    {
        "role": "system",
        "content": instructions 
    },
    {
        "role": "user",
        "content": quotation
    }
    ]
)

raw_json = response.choices[0].message.content

try:
    sup_quo = SupplierQuotation.model_validate_json(raw_json)
    print(sup_quo.supplier_name)
    print(sup_quo.items)

    quo_dict = sup_quo.model_dump()

    missing =[]

    for key, value in quo_dict.items():
        if value is None:
            missing.append(key)

    for index, item in enumerate(quo_dict["items"]):
        for key, value in item.items():
            if value is None:
                missing.append(f"items.{index}.{key}")

    with SessionLocal() as session:
        saved_quotation = create_quotation(
            session,
            sup_quo,
            quotation,
            missing
        )

        session.commit()

        print("Saved quotation ID:", saved_quotation.quotation_id)

except ValidationError as error:
    print(error.errors())




