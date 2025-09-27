import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

# Page setup
st.set_page_config(page_title="AI Business Assistant", page_icon="🤖")

def init_database():
    try:
        return sqlite3.connect('business_data.db')
    except Exception as e:
        st.error(f"Database error: {e}")
        return None

def get_schema():
    conn = init_database()
    if not conn:
        return "Error"
    
    schema_info = []
    cursor = conn.cursor()
    tables = cursor.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
    
    for table in tables:
        columns = cursor.execute(f"PRAGMA table_info({table[0]})").fetchall()
        column_details = [f"{col[1]} ({col[2]})" for col in columns]
        schema_info.append(f"Table: {table[0]}\nColumns: {', '.join(column_details)}")
    
    conn.close()
    return "\n\n".join(schema_info)

def safe_sql_query(sql_query):
    upper_query = sql_query.upper().strip()
    dangerous = ['DROP', 'DELETE', 'INSERT', 'UPDATE', 'ALTER', 'CREATE', 'TRUNCATE']
    
    for op in dangerous:
        if op in upper_query and f"{op} TABLE" in upper_query:
            return False, f"Blocked: {op}"
    
    if not upper_query.startswith('SELECT'):
        return False, "Only SELECT queries allowed"
    
    return True, "Safe"

def manual_sql_generator(question):
    question_lower = question.lower()
    
    if "total sales" in question_lower and "region" in question_lower:
        return "SELECT region, SUM(total_sale) as total_sales FROM sales GROUP BY region ORDER BY total_sales DESC"
    elif "top" in question_lower and "product" in question_lower:
        return "SELECT product_name, SUM(total_sale) as total_revenue FROM sales GROUP BY product_name ORDER BY total_revenue DESC LIMIT 5"
    elif "sales trend" in question_lower:
        return "SELECT date, SUM(total_sale) as daily_sales FROM sales GROUP BY date ORDER BY date"
    elif "customer" in question_lower and "region" in question_lower:
        return "SELECT region, COUNT(*) as customer_count FROM customers GROUP BY region"
    elif "average" in question_lower and "sale" in question_lower:
        return "SELECT AVG(total_sale) as average_sale FROM sales"
    else:
        return "SELECT date, product_name, quantity, total_sale, region FROM sales ORDER BY date DESC LIMIT 10"

def execute_query(sql_query):
    conn = init_database()
    if not conn:
        return None, "Database failed"
    
    try:
        is_safe, message = safe_sql_query(sql_query)
        if not is_safe:
            return None, message
        
        df = pd.read_sql_query(sql_query, conn)
        conn.close()
        return df, None
    except Exception as e:
        conn.close()
        return None, f"SQL error: {str(e)}"

def create_viz(df, question):
    if df.empty:
        return None
    
    try:
        if len(df.columns) == 2:
            x_col, y_col = df.columns[0], df.columns[1]
            if pd.api.types.is_numeric_dtype(df[y_col]):
                if "trend" in question.lower() or 'date' in x_col.lower():
                    return px.line(df, x=x_col, y=y_col, title=question)
                return px.bar(df, x=x_col, y=y_col, title=question)
    except:
        pass
    return None

# Main app
def main():
    st.title("🤖 Business Intelligence Assistant")
    st.write("Ask questions about your sales data!")
    
    with st.expander("📊 Database Info"):
        schema = get_schema()
        st.text(schema)
    
    st.subheader("💡 Try these questions:")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Total sales by region"):
            st.session_state.question = "Show total sales by region"
        if st.button("Top products"):
            st.session_state.question = "What are the top products by revenue?"
    
    with col2:
        if st.button("Sales trend"):
            st.session_state.question = "Show sales trend over time"
        if st.button("Customers per region"):
            st.session_state.question = "How many customers per region?"
    
    question = st.text_input(
        "Your question:",
        value=getattr(st.session_state, 'question', ''),
        placeholder="e.g., 'Show total sales by region'"
    )
    
    if question:
        with st.spinner("Generating SQL..."):
            sql_query = manual_sql_generator(question)
            df, error = execute_query(sql_query)
            
            if error:
                st.error(f"Error: {error}")
            else:
                st.success("✅ Success!")
                st.code(sql_query, language="sql")
                st.dataframe(df)
                
                fig = create_viz(df, question)
                if fig:
                    st.plotly_chart(fig)

if __name__ == "__main__":
    main()