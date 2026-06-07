from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

# 1. GET ALL NOTES
@app.route('/api/notes', methods=['GET'])
def get_notes():
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id, content FROM notes ORDER BY id DESC')
    notes = [{'id': row[0], 'content': row[1]} for row in cursor.fetchall()]
    conn.close()
    return jsonify(notes)

# 2. CREATE NOTE
@app.route('/api/notes', methods=['POST'])
def add_note():
    data = request.json
    if not data or 'content' not in data:
        return jsonify({'error': 'Content required'}), 400
    
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO notes (content) VALUES (?)', (data['content'],))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Note saved successfully!'})

# 3. DELETE NOTE (New 🗑️)
@app.route('/api/notes/<int:note_id>', methods=['DELETE'])
def delete_note(note_id):
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM notes WHERE id = ?', (note_id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Note deleted!'})

# 4. EDIT/UPDATE NOTE (New ✏️)
@app.route('/api/notes/<int:note_id>', methods=['PUT'])
def update_note(note_id):
    data = request.json
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE notes SET content = ? WHERE id = ?', (data['content'], note_id))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Note updated!'})

if __name__ == '__main__':
    init_db()
    app.run(debug=True)