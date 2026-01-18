import os
from flask import render_template, request, jsonify, redirect, url_for, flash, session
from werkzeug.utils import secure_filename
from app.models import app, db, User, Quiz, Question, UserProgress
from app.engine import execute_user_query, get_db_schema

# Sample DB path
UPLOAD_FOLDER = os.path.join('data', 'samples')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def get_current_db():
    db_name = session.get('active_db', 'school.db')
    return os.path.join(UPLOAD_FOLDER, db_name)

@app.route('/')
def index():
    db_path = get_current_db()
    schema = get_db_schema(db_path)
    # List all available databases
    dbs = [f for f in os.listdir(UPLOAD_FOLDER) if f.endswith('.db')]
    return render_template('index.html', schema=schema, active_db=session.get('active_db', 'school.db'), databases=dbs)

@app.route('/switch_db', methods=['POST'])
def switch_db():
    db_name = request.form.get('db_name')
    if db_name:
        session['active_db'] = db_name
    return redirect(url_for('index'))

@app.route('/playground', methods=['POST'])
def playground():
    data = request.get_json()
    query = data.get('query')
    if not query:
        return jsonify({"success": False, "message": "No query provided"})
    
    db_path = get_current_db()
    result = execute_user_query(db_path, query)
    return jsonify(result)

@app.route('/manage-dbs')
def manage_dbs():
    dbs = []
    for f in os.listdir(UPLOAD_FOLDER):
        if f.endswith('.db'):
            path = os.path.join(UPLOAD_FOLDER, f)
            stats = os.stat(path)
            dbs.append({
                'name': f,
                'size': f"{stats.st_size / 1024:.2f} KB",
                'tables': len(get_db_schema(path))
            })
    return render_template('db_manager.html', databases=dbs)

@app.route('/create-db', methods=['POST'])
def create_db():
    name = request.form.get('db_name')
    if name:
        if not name.endswith('.db'): name += '.db'
        path = os.path.join(UPLOAD_FOLDER, name)
        from app.engine import create_new_db
        create_new_db(path)
        flash(f"Database {name} created!", "success")
    return redirect(url_for('manage_dbs'))

@app.route('/upload-db', methods=['POST'])
def upload_db():
    if 'db_file' not in request.files:
        return redirect(request.url)
    file = request.files['db_file']
    if file.filename == '':
        return redirect(request.url)
    if file and file.filename.endswith('.db'):
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        flash(f"Database {filename} uploaded!", "success")
    return redirect(url_for('manage_dbs'))

@app.route('/quizzes')
def list_quizzes():
    quizzes = Quiz.query.all()
    # If no quizzes, let's add some basic ones
    if not quizzes:
        # Module: Foundations
        q1 = Quiz(title="SQLite Basics", description="Master the fundamentals of SELECT and FROM.", difficulty="Beginner")
        db.session.add(q1)
        db.session.commit()
        db.session.add_all([
            Question(quiz_id=q1.id, question_text="Which keyword is used to fetch data from a table?", option_a="GET", option_b="SELECT", option_c="FETCH", option_d="QUERY", correct_option="B"),
            Question(quiz_id=q1.id, question_text="What does '*' mean in 'SELECT * FROM students'?", option_a="All columns", option_b="Everything in the DB", option_c="Nothing", option_d="Filter results", correct_option="A")
        ])

        # Module: Filtering
        q2 = Quiz(title="Filtering Data", description="Learn how to use WHERE and logical operators.", difficulty="Beginner")
        db.session.add(q2)
        db.session.commit()
        db.session.add_all([
            Question(quiz_id=q2.id, question_text="Which clause is used to filter records?", option_a="FILTER", option_b="WHERE", option_c="HAVING", option_d="IF", correct_option="B"),
            Question(quiz_id=q2.id, question_text="How do you select students aged 20 or older?", option_a="WHERE age > 20", option_b="WHERE age >= 20", option_c="WHERE age is 20+", option_d="WHERE age => 20", correct_option="B")
        ])

        # Module: Sorting
        q3 = Quiz(title="Sorting & Limiting", description="Organize your results with ORDER BY.", difficulty="Beginner")
        db.session.add(q3)
        db.session.commit()
        db.session.add_all([
            Question(quiz_id=q3.id, question_text="How do you sort results by name from Z to A?", option_a="ORDER BY name DESC", option_b="ORDER BY name ASC", option_c="SORT name", option_d="ARRANGE name", correct_option="A"),
            Question(quiz_id=q3.id, question_text="Which keyword limits the number of rows returned?", option_a="TOP", option_b="LIMIT", option_c="STOP", option_d="CUT", correct_option="B")
        ])

        # Module: Intermediate
        q4 = Quiz(title="Aggregations", description="Use COUNT, SUM, and AVG functions.", difficulty="Intermediate")
        db.session.add(q4)
        db.session.commit()
        db.session.add_all([
            Question(quiz_id=q4.id, question_text="Which function counts all rows in a table?", option_a="SUM(*)", option_b="COUNT(*)", option_c="TOTAL(*)", option_d="ROWS(*)", correct_option="B"),
            Question(quiz_id=q4.id, question_text="Which function finds the average value?", option_a="MEAN()", option_b="AVG()", option_c="AVERAGE()", option_d="MEDIAN()", correct_option="B")
        ])

        # Module: Joins
        q5 = Quiz(title="Joins & Relationships", description="Connect tables like a pro.", difficulty="Intermediate")
        db.session.add(q5)
        db.session.commit()
        db.session.add_all([
            Question(quiz_id=q5.id, question_text="Which JOIN returns only matching rows from both tables?", option_a="INNER JOIN", option_b="LEFT JOIN", option_c="FULL JOIN", option_d="CROSS JOIN", correct_option="A"),
            Question(quiz_id=q5.id, question_text="What links a child table to a parent table?", option_a="Primary Key", option_b="Foreign Key", option_c="Logic Key", option_d="Link Key", correct_option="B")
        ])

        # Module: Advanced
        q6 = Quiz(title="Tables & Altering", description="Modify the database structure.", difficulty="Advanced")
        db.session.add(q6)
        db.session.commit()
        db.session.add_all([
            Question(quiz_id=q6.id, question_text="Which statement adds a new column to a table?", option_a="UPDATE TABLE", option_b="ALTER TABLE", option_c="CHANGE TABLE", option_d="MODIFY TABLE", correct_option="B"),
            Question(quiz_id=q6.id, question_text="How do you permanently remove a table?", option_a="DELETE TABLE", option_b="DROP TABLE", option_c="REMOVE TABLE", option_d="CLEAR TABLE", correct_option="B")
        ])
        
        db.session.commit()
        quizzes = Quiz.query.all()
    
    # Progress tracking for current user (simple mock for now since login isn't forced)
    completed = []
    total_xp = 0
    return render_template('quizzes.html', quizzes=quizzes, completed=completed, total_xp=total_xp)

@app.route('/api/hint/<int:question_id>')
def get_hint(question_id):
    # For now, generic logic or add hints to model
    return jsonify({"hint": "Try looking at the tutorial section for a similar example!"})

@app.route('/quiz/<int:quiz_id>')
def view_quiz(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    questions = Question.query.filter_by(quiz_id=quiz.id).all()
    return render_template('quiz_view.html', quiz=quiz, questions=questions)

@app.route('/submit_quiz', methods=['POST'])
def submit_quiz():
    # Placeholder for logic
    return jsonify({"success": True, "score": 100})

@app.route('/tutorials')
def tutorials():
    return render_template('tutorials.html')

@app.route('/help')
def help_page():
    return render_template('help.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
