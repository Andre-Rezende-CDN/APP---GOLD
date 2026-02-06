# app.py
# Flet app para cadastro de solicitações de projeto de limpeza/preservação marinha
# Requisitos: Python 3.8+ e Flet
# Instalar: pip install flet

import sqlite3
import csv
from pathlib import Path
from flet import (
    app,
    Page,
    Text,
    TextField,
    ElevatedButton,
    Column,
    Row,
    DataTable,
    DataRow,
    DataCell,
    DataColumn,
    AlertDialog,
    SnackBar,
)

DB_PATH = Path("requests.db")


# --- Banco de dados simples (sqlite) ---
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            organizacao TEXT,
            contato TEXT,
            endereco TEXT,
            latitude TEXT,
            longitude TEXT,
            voluntarios INTEGER,
            descricao TEXT,
            preferencia_data TEXT,
            criado_em TEXT
        )
        """
    )
    conn.commit()
    conn.close()


def add_request(data: dict):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        """
        INSERT INTO requests (nome, organizacao, contato, endereco, latitude, longitude, voluntarios, descricao, preferencia_data, criado_em)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
        """,
        (
            data.get("nome"),
            data.get("organizacao"),
            data.get("contato"),
            data.get("endereco"),
            data.get("latitude"),
            data.get("longitude"),
            data.get("voluntarios") or 0,
            data.get("descricao"),
            data.get("preferencia_data"),
        ),
    )
    conn.commit()
    conn.close()


def get_requests():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        "SELECT id, nome, organizacao, contato, endereco, latitude, longitude, voluntarios, descricao, preferencia_data, criado_em FROM requests ORDER BY criado_em DESC"
    )
    rows = c.fetchall()
    conn.close()
    return rows


def export_csv(path: str):
    rows = get_requests()
    header = [
        "id",
        "nome",
        "organizacao",
        "contato",
        "endereco",
        "latitude",
        "longitude",
        "voluntarios",
        "descricao",
        "preferencia_data",
        "criado_em",
    ]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for r in rows:
            writer.writerow(r)


# --- Interface (UI) ---
def main(page: Page):
    page.title = "Cadastro - Projeto Preservação Marinha"
    page.window_width = 1000
    page.window_height = 700

    init_db()

    snackbar = SnackBar(content=Text(""))
    page.snack_bar = snackbar

    # Campos do formulário
    nome = TextField(label="Nome da pessoa/contato", width=350)
    organizacao = TextField(label="Organização / Comunidade", width=350)
    contato = TextField(label="Contato (telefone / e-mail)", width=350)
    endereco = TextField(label="Endereço/ponto de referência", width=350)
    latitude = TextField(label="Latitude (opcional)", width=170)
    longitude = TextField(label="Longitude (opcional)", width=170)
    voluntarios = TextField(label="Estimativa de voluntários (nº)", width=170)
    preferencia_data = TextField(label="Data preferida (AAAA-MM-DD)", width=170)
    descricao = TextField(
        label="Descrição do local / problemas observados",
        multiline=True,
        width=700,
        height=120,
    )

    # Tabela de solicitações
    data_table = DataTable(
        columns=[
            DataColumn(Text("ID")),
            DataColumn(Text("Nome")),
            DataColumn(Text("Org")),
            DataColumn(Text("Contato")),
            DataColumn(Text("Endereço")),
            DataColumn(Text("Vol.")),
            DataColumn(Text("Data Pref.")),
        ],
        rows=[],
    )

    def refresh_table():
        data_table.rows.clear()
        for r in get_requests():
            row = DataRow(
                cells=[
                    DataCell(Text(str(r[0]))),
                    DataCell(Text(r[1] or "-")),
                    DataCell(Text(r[2] or "-")),
                    DataCell(Text(r[3] or "-")),
                    DataCell(Text(r[4] or "-")),
                    DataCell(Text(str(r[7] or "-"))),
                    DataCell(Text(r[9] or "-")),
                ]
            )
            data_table.rows.append(row)
        page.update()

    refresh_table()

    # Funções dos botões
    def on_submit(e):
        if not nome.value or not contato.value:
            snackbar.content = Text("Preencha ao menos o nome e contato.")
            snackbar.open = True
            page.update()
            return

        try:
            vol = int(voluntarios.value) if voluntarios.value else 0
        except ValueError:
            snackbar.content = Text("Número de voluntários inválido. Use apenas números.")
            snackbar.open = True
            page.update()
            return

        data = {
            "nome": nome.value.strip(),
            "organizacao": organizacao.value.strip(),
            "contato": contato.value.strip(),
            "endereco": endereco.value.strip(),
            "latitude": latitude.value.strip(),
            "longitude": longitude.value.strip(),
            "voluntarios": vol,
            "descricao": descricao.value.strip(),
            "preferencia_data": preferencia_data.value.strip(),
        }

        add_request(data)

        # limpar campos
        nome.value = ""
        organizacao.value = ""
        contato.value = ""
        endereco.value = ""
        latitude.value = ""
        longitude.value = ""
        voluntarios.value = ""
        preferencia_data.value = ""
        descricao.value = ""

        snackbar.content = Text("Solicitação registrada com sucesso!")
        snackbar.open = True
        refresh_table()

    def on_export(e):
        export_path = "solicitacoes_export.csv"
        export_csv(export_path)
        snackbar.content = Text(f"Exportado para: {export_path}")
        snackbar.open = True
        page.update()

    def on_delete_all(e):
        dlg = AlertDialog(
            title=Text("Confirmar"),
            content=Text(
                "Deseja realmente apagar todas as solicitações? Essa ação é irreversível."
            ),
            actions=[
                ElevatedButton("Cancelar", on_click=lambda ev: (dlg.close(), page.update())),
                ElevatedButton(
                    "Apagar tudo",
                    on_click=lambda ev: (
                        delete_all(),
                        dlg.close(),
                        refresh_table(),
                        page.update(),
                    ),
                ),
            ],
        )
        page.dialog = dlg
        dlg.open = True
        page.update()

    def delete_all():
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("DELETE FROM requests")
        conn.commit()
        conn.close()
        snackbar.content = Text("Todas as solicitações foram apagadas.")
        snackbar.open = True

    # Botões
    submit_button = ElevatedButton("Enviar solicitação", on_click=on_submit)
    export_button = ElevatedButton("Exportar CSV", on_click=on_export)
    delete_all_button = ElevatedButton("Apagar todas", on_click=on_delete_all)

    # Organização da página
    form = Column(
        [
            Text("Formulário de solicitação", size=18),
            nome,
            Row([organizacao, contato]),
            endereco,
            Row([latitude, longitude, voluntarios, preferencia_data]),
            descricao,
            Row([submit_button, export_button, delete_all_button], spacing=20),
        ],
        spacing=10,
    )

    right_panel = Column(
        [
            Text("Solicitações registradas", size=18),
            data_table,
            Text("Obs: dados armazenados em 'requests.db' (SQLite)."),
        ],
        spacing=8,
    )

    page.add(Row([form, right_panel], spacing=40, alignment="start"))


if __name__ == "__main__":
    app(target=main)
