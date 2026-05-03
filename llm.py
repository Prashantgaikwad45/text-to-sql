def generate_sql(user_query, schema):
    query = user_query.lower()

    # Show all
    if "all students" in query:
        return "SELECT * FROM students;"

    # Marks greater than
    elif "marks above" in query or "marks greater than" in query:
        number = ''.join(filter(str.isdigit, query))
        return f"SELECT * FROM students WHERE marks > {number};"

    # Marks less than
    elif "marks below" in query or "marks less than" in query:
        number = ''.join(filter(str.isdigit, query))
        return f"SELECT * FROM students WHERE marks < {number};"

    # Department filter
    elif "cs" in query:
        return "SELECT * FROM students WHERE department = 'CS';"

    elif "it" in query:
        return "SELECT * FROM students WHERE department = 'IT';"

    # Default
    else:
        return "SELECT * FROM students;"