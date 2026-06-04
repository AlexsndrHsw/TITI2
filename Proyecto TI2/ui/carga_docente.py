from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem
)

import sqlite3


class CargaDocente(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        titulo = QLabel("Carga Académica Docente")

        self.tabla = QTableWidget()

        self.tabla.setColumnCount(3)

        self.tabla.setHorizontalHeaderLabels([
            "Docente",
            "Cursos",
            "Horas"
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
            d.nombre,
            COUNT(a.id),
            COALESCE(
                SUM(h.horas_pedagogicas),
                0
            )

        FROM docentes d

        LEFT JOIN asignaciones a
            ON d.id = a.docente_id

        LEFT JOIN horarios_central h
            ON a.curso_id = h.curso_id

        GROUP BY d.id

        ORDER BY 3 DESC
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