from flask import Flask, request, jsonify
from db import get_connection
from mysql.connector import IntegrityError, Error

app = Flask(__name__)

def row_to_dict(row, columns):
    return {col: row[idx] for idx, col in enumerate(columns)}

@app.route("/usuarios", methods=["GET"])
def listar_usuarios():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, email, criado_em FROM usuarios")
    rows = cursor.fetchall()
    cols = [d[0] for d in cursor.description]
    usuarios = [row_to_dict(r, cols) for r in rows]
    cursor.close()
    conn.close()
    return jsonify(usuarios), 200

@app.route("/usuarios", methods=["POST"])
def criar_usuario():
    data = request.get_json()
    if not data or "nome" not in data or "email" not in data:
        return jsonify({"erro": "Body deve conter 'nome' e 'email'"}), 400

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO usuarios (nome, email) VALUES (%s, %s)",
                       (data["nome"], data["email"]))
        conn.commit()
        return jsonify({"id": cursor.lastrowid, **data}), 201
    except IntegrityError:
        return jsonify({"erro": "Email duplicado"}), 409
    finally:
        cursor.close()
        conn.close()

@app.route("/usuarios/<int:uid>", methods=["PUT"])
def atualizar(uid):
    data = request.get_json()
    if not data:
        return jsonify({"erro": "Nada enviado"}), 400

    fields = []
    values = []
    for k in ("nome","email"):
        if k in data:
            fields.append(f"{k}=%s")
            values.append(data[k])
    if not fields:
        return jsonify({"erro": "Nada para atualizar"}), 400

    values.append(uid)
    sql = f"UPDATE usuarios SET {', '.join(fields)} WHERE id=%s"

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM usuarios WHERE id=%s",(uid,))
    if cursor.fetchone() is None:
        return jsonify({"erro":"Usuário não encontrado"}),404

    try:
        cursor.execute(sql, tuple(values))
        conn.commit()
        return jsonify({"mensagem":"Usuário atualizado"}),200
    except IntegrityError:
        return jsonify({"erro":"Email duplicado"}),409
    finally:
        cursor.close()
        conn.close()

@app.route("/usuarios/<int:uid>", methods=["DELETE"])
def deletar(uid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM usuarios WHERE id=%s",(uid,))
    if cursor.fetchone() is None:
        return jsonify({"erro":"Usuário não encontrado"}),404
    cursor.execute("DELETE FROM usuarios WHERE id=%s",(uid,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensagem":"Usuário removido"}),200

if __name__ == "__main__":
    app.run(debug=True)
