from utils.db import get_connection
from models.usuario_model import Usuario
import hashlib

def cadastrar_usuario(usuario, senha):
    conn = get_connection()
    cursor = conn.cursor()
    senha_hash = hashlib.sha256(senha.encode()).hexdigest()
    cursor.execute("INSERT INTO usuarios (usuario, senha) VALUES (?, ?)", (usuario, senha_hash))
    conn.commit()
    conn.close()

def validar_login(usuario, senha):
    conn = get_connection()
    cursor = conn.cursor()
    senha_hash = hashlib.sha256(senha.encode()).hexdigest()
    cursor.execute("SELECT id, usuario, senha FROM usuarios WHERE usuario = ? AND senha = ?", (usuario, senha_hash))
    resultado = cursor.fetchone()
    conn.close()

    if resultado:
        id_, usuario_db, senha_db = resultado
        return Usuario(id_, usuario_db, senha_db)
    else:
        return None
