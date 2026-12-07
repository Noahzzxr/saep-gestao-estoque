"""SAEP - Sistema de Gestão de Estoque (Flask + MySQL)."""
import hashlib
import os
import unicodedata
from datetime import date, datetime
from functools import wraps

import pymysql
from flask import Flask, flash, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "saep-estoque-chave-dev")

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "port": int(os.environ.get("DB_PORT", "3306")),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", ""),
    "database": os.environ.get("DB_NAME", "saep_db"),
    "charset": "utf8mb4",
    "cursorclass": pymysql.cursors.DictCursor,
    "autocommit": False,
}


# ---------------------------------------------------------------------------
# Banco de dados
# ---------------------------------------------------------------------------
def conectar():
    return pymysql.connect(**DB_CONFIG)


def consultar(sql, params=(), um=False):
    con = conectar()
    try:
        with con.cursor() as cur:
            cur.execute(sql, params)
            return cur.fetchone() if um else cur.fetchall()
    finally:
        con.close()


def executar(sql, params=()):
    con = conectar()
    try:
        with con.cursor() as cur:
            cur.execute(sql, params)
        con.commit()
    finally:
        con.close()


def hash_senha(senha):
    return hashlib.sha256(senha.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# Algoritmo de ordenação (Entrega 7): Insertion Sort por nome do produto
# ---------------------------------------------------------------------------
def chave_alfabetica(texto):
    """Remove acentos e ignora maiúsculas para comparar nomes."""
    sem_acento = unicodedata.normalize("NFKD", texto)
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    return sem_acento.casefold()


def ordenar_por_nome(produtos):
    """Insertion sort: ordena a lista de produtos em ordem alfabética."""
    lista = list(produtos)
    for i in range(1, len(lista)):
        atual = lista[i]
        chave = chave_alfabetica(atual["nome"])
        j = i - 1
        while j >= 0 and chave_alfabetica(lista[j]["nome"]) > chave:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = atual
    return lista


# ---------------------------------------------------------------------------
# Autenticação
# ---------------------------------------------------------------------------
def login_obrigatorio(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        if "id_usuario" not in session:
            flash("Faça login para acessar o sistema.", "erro")
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapper


@app.route("/", methods=["GET"])
def index():
    return redirect(url_for("principal") if "id_usuario" in session else url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    usuario = request.form.get("login", "").strip()
    senha = request.form.get("senha", "")
    if not usuario or not senha:
        flash("Informe usuário e senha.", "erro")
        return redirect(url_for("login"))

    registro = consultar(
        "SELECT id_usuario, nome FROM usuario WHERE login = %s AND senha = %s",
        (usuario, hash_senha(senha)),
        um=True,
    )
    if not registro:
        flash("Usuário ou senha inválidos. Tente novamente.", "erro")
        return redirect(url_for("login"))

    session.clear()
    session["id_usuario"] = registro["id_usuario"]
    session["nome"] = registro["nome"]
    return redirect(url_for("principal"))


@app.route("/logout")
def logout():
    session.clear()
    flash("Você saiu do sistema.", "ok")
    return redirect(url_for("login"))


# ---------------------------------------------------------------------------
# Interface principal
# ---------------------------------------------------------------------------
@app.route("/principal")
@login_obrigatorio
def principal():
    resumo = consultar(
        """SELECT COUNT(*) AS total,
                  COALESCE(SUM(estoque_atual < estoque_minimo), 0) AS abaixo
           FROM produto""",
        um=True,
    )
    return render_template("principal.html", resumo=resumo)


# ---------------------------------------------------------------------------
# Cadastro de produto
# ---------------------------------------------------------------------------
CAMPOS_PRODUTO = ("nome", "categoria", "material", "tamanho", "peso_gramas",
                  "descricao", "estoque_atual", "estoque_minimo")


def validar_produto(form, novo):
    erros = []
    dados = {c: form.get(c, "").strip() for c in CAMPOS_PRODUTO}

    if len(dados["nome"]) < 3 or len(dados["nome"]) > 100:
        erros.append("Nome deve ter entre 3 e 100 caracteres.")
    if not dados["categoria"]:
        erros.append("Categoria é obrigatória.")
    if not dados["material"]:
        erros.append("Material é obrigatório.")

    if dados["peso_gramas"]:
        try:
            peso = float(dados["peso_gramas"].replace(",", "."))
            if peso <= 0:
                raise ValueError
            dados["peso_gramas"] = peso
        except ValueError:
            erros.append("Peso deve ser um número maior que zero.")
    else:
        dados["peso_gramas"] = None

    campos_int = ["estoque_minimo"] + (["estoque_atual"] if novo else [])
    for campo in campos_int:
        rotulo = "Estoque mínimo" if campo == "estoque_minimo" else "Estoque inicial"
        try:
            valor = int(dados[campo])
            if valor < 0:
                raise ValueError
            dados[campo] = valor
        except ValueError:
            erros.append(f"{rotulo} deve ser um número inteiro maior ou igual a zero.")

    dados["tamanho"] = dados["tamanho"] or None
    dados["descricao"] = dados["descricao"] or None
    return dados, erros


@app.route("/produtos")
@login_obrigatorio
def produtos():
    busca = request.args.get("busca", "").strip()
    if busca:
        termo = f"%{busca}%"
        lista = consultar(
            """SELECT * FROM produto
               WHERE nome LIKE %s OR categoria LIKE %s OR material LIKE %s
               ORDER BY nome""",
            (termo, termo, termo),
        )
    else:
        lista = consultar("SELECT * FROM produto ORDER BY nome")

    editar = None
    id_editar = request.args.get("editar", type=int)
    if id_editar:
        editar = consultar("SELECT * FROM produto WHERE id_produto = %s", (id_editar,), um=True)
    return render_template("produtos.html", produtos=lista, busca=busca, editar=editar)


@app.route("/produtos/salvar", methods=["POST"])
@login_obrigatorio
def salvar_produto():
    id_produto = request.form.get("id_produto", type=int)
    dados, erros = validar_produto(request.form, novo=id_produto is None)
    if erros:
        for erro in erros:
            flash(erro, "erro")
        destino = url_for("produtos", editar=id_produto) if id_produto else url_for("produtos")
        return redirect(destino)

    if id_produto:
        executar(
            """UPDATE produto SET nome=%s, categoria=%s, material=%s, tamanho=%s,
                      peso_gramas=%s, descricao=%s, estoque_minimo=%s
               WHERE id_produto=%s""",
            (dados["nome"], dados["categoria"], dados["material"], dados["tamanho"],
             dados["peso_gramas"], dados["descricao"], dados["estoque_minimo"], id_produto),
        )
        flash("Produto atualizado com sucesso.", "ok")
    else:
        executar(
            """INSERT INTO produto (nome, categoria, material, tamanho, peso_gramas,
                                   descricao, estoque_atual, estoque_minimo)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
            tuple(dados[c] for c in CAMPOS_PRODUTO),
        )
        flash("Produto cadastrado com sucesso.", "ok")
    return redirect(url_for("produtos"))


@app.route("/produtos/<int:id_produto>/excluir", methods=["POST"])
@login_obrigatorio
def excluir_produto(id_produto):
    executar("DELETE FROM produto WHERE id_produto = %s", (id_produto,))
    flash("Produto excluído.", "ok")
    return redirect(url_for("produtos"))


# ---------------------------------------------------------------------------
# Gestão de estoque
# ---------------------------------------------------------------------------
@app.route("/estoque")
@login_obrigatorio
def estoque():
    lista = ordenar_por_nome(consultar("SELECT * FROM produto"))
    abaixo = [p for p in lista if p["estoque_atual"] < p["estoque_minimo"]]
    historico = consultar(
        """SELECT m.*, p.nome AS produto, u.nome AS responsavel
           FROM movimentacao m
           JOIN produto p ON p.id_produto = m.id_produto
           JOIN usuario u ON u.id_usuario = m.id_usuario
           ORDER BY m.data_movimentacao DESC, m.id_movimentacao DESC
           LIMIT 50"""
    )
    return render_template("estoque.html", produtos=lista, abaixo=abaixo,
                           historico=historico, hoje=date.today().isoformat())


@app.route("/estoque/movimentar", methods=["POST"])
@login_obrigatorio
def movimentar():
    id_produto = request.form.get("id_produto", type=int)
    tipo = request.form.get("tipo", "")
    quantidade = request.form.get("quantidade", type=int)
    data_txt = request.form.get("data_movimentacao", "")
    observacao = request.form.get("observacao", "").strip() or None

    erros = []
    if not id_produto:
        erros.append("Selecione um produto.")
    if tipo not in ("ENTRADA", "SAIDA"):
        erros.append("Selecione o tipo de movimentação.")
    if not quantidade or quantidade <= 0:
        erros.append("Quantidade deve ser um número inteiro maior que zero.")
    try:
        data_mov = datetime.strptime(data_txt, "%Y-%m-%d").date()
        if data_mov > date.today():
            erros.append("A data da movimentação não pode ser futura.")
    except ValueError:
        erros.append("Informe uma data válida.")
    if erros:
        for erro in erros:
            flash(erro, "erro")
        return redirect(url_for("estoque"))

    con = conectar()
    try:
        with con.cursor() as cur:
            cur.execute("SELECT * FROM produto WHERE id_produto = %s FOR UPDATE", (id_produto,))
            produto = cur.fetchone()
            if not produto:
                con.rollback()
                flash("Produto não encontrado.", "erro")
                return redirect(url_for("estoque"))

            if tipo == "SAIDA" and quantidade > produto["estoque_atual"]:
                con.rollback()
                flash(f"Saída maior que o estoque disponível ({produto['estoque_atual']}).", "erro")
                return redirect(url_for("estoque"))

            novo = produto["estoque_atual"] + (quantidade if tipo == "ENTRADA" else -quantidade)
            cur.execute("UPDATE produto SET estoque_atual = %s WHERE id_produto = %s", (novo, id_produto))
            cur.execute(
                """INSERT INTO movimentacao (id_produto, id_usuario, tipo, quantidade,
                                             data_movimentacao, observacao)
                   VALUES (%s, %s, %s, %s, %s, %s)""",
                (id_produto, session["id_usuario"], tipo, quantidade, data_mov, observacao),
            )
        con.commit()
    finally:
        con.close()

    flash(f"{'Entrada' if tipo == 'ENTRADA' else 'Saída'} de {quantidade} un. registrada para {produto['nome']}.", "ok")
    if novo < produto["estoque_minimo"]:
        flash(f"ALERTA: {produto['nome']} está com {novo} un., abaixo do mínimo de {produto['estoque_minimo']}.", "alerta")
    return redirect(url_for("estoque"))


if __name__ == "__main__":
    app.run(debug=True)
