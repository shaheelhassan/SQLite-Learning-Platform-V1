import sqlite3
import os

def create_sample_db():
    db_path = os.path.join('data', 'samples', 'school.db')
    if os.path.exists(db_path):
        os.remove(db_path)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create Students table
    cursor.execute('''
    CREATE TABLE students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER,
        grade TEXT,
        city TEXT
    )
    ''')
    
    students = [
        (1, 'Alice Smith', 20, 'A', 'New York'),
        (2, 'Bob Johnson', 22, 'B', 'Los Angeles'),
        (3, 'Charlie Brown', 19, 'A', 'Chicago'),
        (4, 'David Wilson', 21, 'C', 'Houston'),
        (5, 'Eva Davis', 20, 'B', 'Phoenix')
    ]
    cursor.executemany('INSERT INTO students VALUES (?,?,?,?,?)', students)
    
    # Create Courses table
    cursor.execute('''
    CREATE TABLE courses (
        id INTEGER PRIMARY KEY,
        course_name TEXT NOT NULL,
        instructor TEXT
    )
    ''')
    
    courses = [
        (1, 'Computer Science', 'Dr. Aris'),
        (2, 'Mathematics', 'Prof. Euler'),
        (3, 'History', 'Dr. Herodotus')
    ]
    cursor.executemany('INSERT INTO courses VALUES (?,?,?)', courses)
    
    # Create Enrollments
    cursor.execute('''
    CREATE TABLE enrollments (
        student_id INTEGER,
        course_id INTEGER,
        grade TEXT,
        FOREIGN KEY(student_id) REFERENCES students(id),
        FOREIGN KEY(course_id) REFERENCES courses(id)
    )
    ''')
    
    enrollments = [
        (1, 1, 'A'), (1, 2, 'B'),
        (2, 1, 'B'), (3, 3, 'A'),
        (4, 2, 'C'), (5, 1, 'A')
    ]
    cursor.executemany('INSERT INTO enrollments VALUES (?,?,?)', enrollments)
    
    conn.commit()
    conn.close()
    print(f"Sample database created at {db_path}")

if __name__ == "__main__":
    os.makedirs(os.path.join('data', 'samples'), exist_ok=True)
    create_sample_db()
