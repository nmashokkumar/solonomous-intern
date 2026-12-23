# Week 4 — AI Engineering Practice Projects

**Goal:** Build two small, working systems before the assigned project. Selected for AI engineering learning value, not difficulty. These are practice briefs, not the official project assignment.

## 1. Supplier Quote Reader

**Glimpse:** A construction company receives supplier quotations as PDFs or text. The system reads a quote, extracts the important details, flags missing information and saves validated records.

**Customer:** Construction contractors and procurement teams who manually enter supplier quotations.

**Domain knowledge:** A quotation contains supplier details, item names, quantities, units (kg, bags, pieces), unit prices and sometimes taxes. The quoted price is not necessarily the final order price.

**Tech stack:** Python, FastAPI, Pydantic, PostgreSQL, SQLAlchemy, LLM API, PDF text extraction (pypdf), pytest.

**Development ideas:**
- Start with synthetic text-based PDF quotes; handle scanned PDFs later using a vision model.
- Define the expected structured output: supplier, quote date, items, quantities, units, unit prices and missing fields.
- Use system instructions and a few examples to guide the LLM. Unknown values must remain null, not guessed.
- Validate output with Pydantic. Calculate totals using Python/decimal arithmetic, not the LLM.
- Model the database using suppliers, quotations and quotation items. Keep the original quote for verification.
- Test missing prices, multiple items, invalid quantities and incorrect model output.

**AI decisions:** LLM and structured output are required. Fine-tuning, embeddings and RAG are not required. Later, pgvector could support searching and comparing historical quotes.

**How to run:** Start PostgreSQL and FastAPI locally. Use Swagger UI to upload a quote, inspect the extracted records and retrieve saved quotations.

## 2. Course Question Helper

**Glimpse:** Upload a course chapter and ask questions. The system retrieves relevant passages and uses an LLM to answer with section or page citations. It declines questions not covered by the chapter.

**Customer:** Students, teachers and educational institutes.

**Domain knowledge:** Understand chapters, sections, learning objectives and the difference between an answer supported by course material and general knowledge.

**Tech stack:** Python, FastAPI, Pydantic, PostgreSQL, SQLAlchemy, pgvector, LangChain, embedding model, LLM API, pytest.

**Development ideas:**
- Start with a small, synthetic course chapter with clear headings and page numbers.
- Split the document into meaningful chunks and store their text, embeddings and source metadata.
- Embed the student's question and retrieve the most relevant chunks using pgvector.
- Pass only the retrieved context to the LLM. Require citations and explicitly decline unsupported questions.
- Validate a structured response containing the answer, citations and whether the question is covered. Check citations against retrieved sources.
- Test paraphrased questions, unrelated questions and misleading or incomplete context.

**AI decisions:** LLM, embeddings, prompt engineering and basic RAG are required for this design. Fine-tuning is not needed. Try hybrid search or reranking only after measuring a retrieval failure.

**How to run:** Start PostgreSQL with pgvector and FastAPI. Use Swagger UI to upload and index a chapter, ask questions and inspect answers and their sources.

---

## Common completion checklist

- Create a small synthetic dataset and a relational data model before coding.
- Implement API input validation, database persistence, error handling and pytest tests.
- Record extraction accuracy (Project 1) or retrieval and answer accuracy (Project 2), plus latency and token usage where available.
- Write a README covering dependencies, environment variables, database setup, server startup and a demo.
- Keep the scope small: no frontend, agents or deployment needed for this practice.
- Write every line of code yourself; use official documentation. Fine-tuning and KV cache are useful separate learning topics, not compulsory project features.

**Why these two?** They cover the two distinct core LLM workflows: converting unstructured documents into reliable business records, and answering questions from retrieved knowledge.

*Source: Solonomous AI Engineering Internship Syllabus V2.2, Week 4 — Month 1 gate project (printed page 4). Technology choices and extensions are recommendations for practice.*
