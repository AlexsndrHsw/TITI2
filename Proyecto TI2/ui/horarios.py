from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem
)

import sqlite3


class Horarios(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        titulo = QLabel("Horarios enviados por Central")

        self.tabla = QTableWidget()

        self.tabla.setColumnCount(8)

        self.tabla.setHorizontalHeaderLabels([
            "ID",
            "Curso",
            "Día",
            "Inicio",
            "Fin",
            "Turno",
            "Horas",
            "Ambiente Requerido"
        ])

        layout.addWidget(titulo)
        layout.addWidget(self.tabla)

        self.setLayout(layout)

        self.cargar_datos()

    def cargar_datos(self):

        conn = sqlite3.connect("horarios.db")
        cursor = conn.cursor()

        cursor.execute("""
        SELECT
            h.id,
            c.nombre,
            h.dia,
            h.hora_inicio,
            h.hora_fin,
            h.turno,
            h.horas_pedagogicas,
            h.ambiente_requerido
        FROM horarios_central h
        JOIN cursos c
            ON h.curso_id = c.id
        """)

        datos = cursor.fetchall()

        self.tabla.setRowCount(len(datos))

        for fila, registro in enumerate(datos):

            for columna, valor in enumerate(registro):

                self.tabla.setItem(
                    fila,
                    columna,
                    QTableWidgetItem(str(valor))
                )

        conn.close()