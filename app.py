import streamlit as st
import pandas as pd
from llm import generate_sql
from db import run_query, init_db
from prompt import schema

# Page config
st.set_page_config(page_title="Text to SQL Converter", layout="centered")

# Title
st.title("🧠 Text to SQL Converter")

st.write("Convert natural language into SQL queries and view results instantly.")

# Initialize database
init_db()

# Input box
query = st.text_input("Ask your database:")

# Example queries
st.markdown("### 💡 Example Queries:")
st.write("- show all students")
st.write("- students with marks above 80")
st.write("- students in cs department")

# Run button
if st.button("Run"):
    if query.strip() == "":
        st.warning("Please enter a query")
    else:
        # Generate SQL
        sql = generate_sql(query, schema)

        st.subheader("🧾 Generated SQL")
        st.code(sql, language="sql")

        try:
            # Run SQL
            result = run_query(sql)

            # Convert to table
            if result:
                df = pd.DataFrame(result, columns=["ID", "Name", "Marks", "Department"])
                st.subheader("📊 Result")
                st.dataframe(df)
            else:
                st.info("No data found")

        except Exception as e:
            st.error(f"Error: {e}")