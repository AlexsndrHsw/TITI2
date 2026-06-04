from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem
)

import sqlite3


class Asignaciones(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        titulo = QLabel("Asignaciones Generadas")

        self.tabla = QTableWidget()

        self.tabla.setColumnCount(6)

        self.tabla.setHorizontalHeaderLabels([
            "Curso",
            "Docente",
            "Ambiente",
            "Día",
            "Horario",
            "Estado"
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
            c.nombre,
            d.nombre,
            a.nombre,
            ag.dia,
            ag.hora_inicio || ' - ' || ag.hora_fin,
            ag.estado

        FROM asignaciones ag

        INNER JOIN cursos c
            ON ag.curso_id = c.id

        INNER JOIN docentes d
            ON ag.docente_id = d.id

        INNER JOIN ambientes a
            ON ag.ambiente_id = a.id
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
        self.tabla.resizeColumnsToContents()