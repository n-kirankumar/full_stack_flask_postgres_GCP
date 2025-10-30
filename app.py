from flask import Flask, jsonify, request, render_template
import psycopg2

app = Flask(__name__)


# --- Database Connection Function ---
def get_db_connection():
    conn = psycopg2.connect(
        host="35.184.187.226",
        database="postgres",
        user="postgres",
        password="Nkiran008@"
    )
    return conn


# --- Frontend route ---
@app.route('/')
def home():
    return render_template('index.html')


# --- GET all students ---
@app.route('/students', methods=['GET'])
def get_students():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM students ORDER BY id;')
    students = cur.fetchall()
    cur.close()
    conn.close()

    result = []
    for row in students:
        result.append({
            'id': row[0],
            'name': row[1],
            'age': row[2],
            'grade': row[3]
        })
    return jsonify(result), 200


# --- POST new student ---
@app.route('/students', methods=['POST'])
def add_student():
    data = request.json
    name = data.get('name')
    age = data.get('age')
    grade = data.get('grade')

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        'INSERT INTO students (name, age, grade) VALUES (%s, %s, %s) RETURNING id;',
        (name, age, grade)
    )
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({'message': 'Student added successfully!', 'id': new_id}), 201


# --- PUT (update all fields) ---
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.json
    name = data.get('name')
    age = data.get('age')
    grade = data.get('grade')

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        'UPDATE students SET name=%s, age=%s, grade=%s WHERE id=%s;',
        (name, age, grade, id)
    )
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({'message': 'Student updated successfully!'}), 200


# --- DELETE student ---
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM students WHERE id=%s;', (id,))
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({'message': 'Student deleted successfully!'}), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
