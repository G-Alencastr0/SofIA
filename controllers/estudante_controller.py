from utils.db import get_connection
from models.estudante_model import Estudante

def adicionar_estudante(nome, idade, curso, matricula, email, sexo):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO estudantes (nome, idade, curso, matricula, email, sexo) VALUES (?, ?, ?, ?, ?,?)", 
                   (nome, idade, curso, matricula, email, sexo))
    conn.commit()
    conn.close()

def listar_estudantes():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, idade, curso, matricula, email, sexo FROM estudantes")
    rows = cursor.fetchall()
    conn.close()
    return [Estudante(*row) for row in rows]

def estudante_existe(nome, matricula):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT COUNT(*) FROM estudantes WHERE nome = ? OR matricula = ?", 
        (nome, matricula)
    )
    count = cursor.fetchone()[0]
    conn.close()
    return count > 0

def excluir_estudante(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM estudantes WHERE id = ?", (id,))
    conn.commit()
    conn.close()


