import sqlite3
import pandas as pd
import os

def execute_user_query(db_path, query):
    """
    Executes a user query safely against a specified database.
    """
    try:
        if not os.path.exists(db_path):
            return {"success": False, "message": "Database file not found."}
            
        conn = sqlite3.connect(db_path)
        
        # Check if it's a SELECT query to be safe (basic check)
        is_select = query.strip().upper().startswith("SELECT")
        
        if is_select:
            df = pd.read_sql_query(query, conn)
            result = {
                "success": True,
                "data": df.to_dict(orient='records'),
                "columns": list(df.columns),
                "message": f"Query executed successfully. {len(df)} rows returned."
            }
        else:
            # Allow non-select queries for "Defining attributes" (CREATE, INSERT, etc.)
            cursor = conn.cursor()
            cursor.execute(query)
            conn.commit()
            result = {
                "success": True,
                "data": [],
                "columns": [],
                "message": "Statement executed successfully."
            }
        
        conn.close()
        return result
    except Exception as e:
        return {
            "success": False,
            "message": str(e)
        }

def get_db_schema(db_path):
    """Returns the schema of the database to help users write queries."""
    try:
        if not os.path.exists(db_path):
            return {}
            
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        schema = {}
        for (table_name,) in tables:
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            schema[table_name] = [col[1] for col in columns]
        
        conn.close()
        return schema
    except Exception as e:
        return {"error": str(e)}

def create_new_db(path):
    try:
        conn = sqlite3.connect(path)
        conn.close()
        return True
    except:
        return False
