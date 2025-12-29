from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)

# MySQL connection
conn = pymysql.connect(
    host="localhost",
    user="root",       
    password="adil",   
    database="project"
)
cursor = conn.cursor()

# Home route - display tasks
@app.route('/')
def index():
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    return render_template('index.html', tasks=tasks)

# Add task
@app.route('/add', methods=['POST'])
def add_task():
    task_name = request.form['task']
    cursor.execute("INSERT INTO tasks (name) VALUES (%s)", (task_name,))
    conn.commit()
    return redirect('/')

# Update task
@app.route('/update/<int:id>', methods=['POST'])
def update_task(id):
    new_name = request.form['task']
    cursor.execute("UPDATE tasks SET name=%s WHERE id=%s", (new_name, id))
    conn.commit()
    return redirect('/')

# Delete task
@app.route('/delete/<int:id>')
def delete_task(id):
    cursor.execute("DELETE FROM tasks WHERE id=%s", (id,))
    conn.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
