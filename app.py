from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Función para conectar a la base de datos
def conectar_db():
    conn = sqlite3.connect('base_datos.db')
    conn.row_factory = sqlite3.Row # Permite acceder a las columnas por su nombre
    return conn

# Crear la tabla si no existe al iniciar la app
def inicializar_db():
    conn = conectar_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS tareas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descripcion TEXT
        )
    ''')
    conn.commit()
    conn.close()

# --- RUTAS CRUD ---

# 1. LEER (Read) - Mostrar todas las tareas
@app.route('/')
def index():
    conn = conectar_db()
    tareas = conn.execute('SELECT * FROM tareas').fetchall()
    conn.close()
    return render_template('index.html', tareas=tareas)

# 2. CREAR (Create) - Añadir nueva tarea
@app.route('/crear', methods=['POST'])
def crear():
    titulo = request.form['titulo']
    descripcion = request.form['descripcion']
    
    if titulo:
        conn = conectar_db()
        conn.execute('INSERT INTO tareas (titulo, descripcion) VALUES (?, ?)', (titulo, descripcion))
        conn.commit()
        conn.close()
    return redirect(url_for('index'))

# 3. ACTUALIZAR (Update) - Formulario y guardado
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    conn = conectar_db()
    
    if request.method == 'POST':
        nuevo_titulo = request.form['titulo']
        nueva_descripcion = request.form['descripcion']
        
        conn.execute('UPDATE tareas SET titulo = ?, descripcion = ? WHERE id = ?', (nuevo_titulo, nueva_descripcion, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    # Si es GET, busca la tarea actual para mostrarla en el formulario
    tarea = conn.execute('SELECT * FROM tareas WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('editar.html', tarea=tarea)

# 4. ELIMINAR (Delete) - Borrar tarea
@app.route('/eliminar/<int:id>')
def eliminar(id):
    conn = conectar_db()
    conn.execute('DELETE FROM tareas WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    inicializar_db()
    app.run(debug=True)