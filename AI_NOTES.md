# AI Usage Notes

## 1. Code Generation Attribution
- AI-generated: the initial FastAPI app structure, Pydantic models, and the first test cases were created with AI assistance.
- Handcrafted / modified: the routing logic, in-memory storage handling, total calculation behavior, and the final test assertions were refined manually to match the assignment requirements.

## 2. Validation and Changes
- I validated the endpoints by running the pytest suite locally after implementation.
- I changed the default POST behavior to return HTTP 201 Created so it aligns better with REST conventions.
- I adjusted category filtering to be case-insensitive so requests like ?category=food still work for stored entries labeled Food.

## 3. Rejected AI Suggestions
- I chose not to add a database layer such as SQLAlchemy or SQLite because the assignment allows in-memory storage and keeping the solution lightweight makes it easier to run and test in a clean environment.
