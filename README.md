# Text-to-SQL Demo (Rule-Based)

A lightweight **Streamlit + SQLite** prototype that translates simple natural-language phrases into SQL queries against a small sample `students` table.

> **Important note:** Despite the filename `llm.py`, this project does **not** use an LLM or external API. `generate_sql()` currently uses hardcoded `if/elif` keyword rules.

## Project Structure
```text
├── app.py             # Streamlit UI
├── db.py              # SQLite initialization and query runner
├── llm.py             # Rule-based keyword-to-SQL translator (no LLM)
├── prompt.py          # Schema description string
├── requirements.txt   # streamlit, pandas
└── students.db        # Sample SQLite database (auto-recreated on run)
```

## Database Schema
`students(id INTEGER PRIMARY KEY, name TEXT, marks INTEGER, department TEXT)`

Seeded sample rows: `Rahul (85, CS)`, `Amit (72, IT)`, `Sneha (90, CS)`, `Priya (65, EXTC)`.

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Supported Query Phrases
- `"show all students"` → `SELECT * FROM students;`
- `"marks above <N>"` / `"marks greater than <N>"` → `WHERE marks > <N>`
- `"marks below <N>"` / `"marks less than <N>"` → `WHERE marks < <N>`
- `"cs"` → `WHERE department = 'CS'`
- `"it"` → `WHERE department = 'IT'`
- Any other input falls back to `SELECT * FROM students;`.

## Known Limitations
- Keyword matching only (no LLM integration yet).
- Queries containing `"marks above"` / `"marks below"` without digits generate invalid SQL (`WHERE marks > ;`), and multiple numbers concatenate (e.g., `"70 and 80"` → `7080`).
- No filter rule exists for the `EXTC` department.
- `init_db()` runs on every Streamlit rerun, resetting the table contents.
- Compiled `__pycache__/*.pyc` files and `students.db` are currently tracked in git.
