from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QTableWidget, QTableWidgetItem,
    QPushButton, QLineEdit
)

import sqlite3


class Ambientes(QWidget):

    def __init__(self):
        super().__init__()

        # ======================
        # LAYOUT PRIMERO
        # ======================
        layout = QVBoxLayout()

        titulo = QLabel("Gestión de Ambientes")

        # ======================
        # INPUTS
        # ======================
        self.input_nombre = QLineEdit()
        self.input_nombre.setPlaceholderText("Nombre")

        self.input_tipo = QLineEdit()
        self.input_tipo.setPlaceholderText("Tipo")

        self.input_capacidad = QLineEdit()
        self.input_capacidad.setPlaceholderText("Capacidad")

        # ======================
        # BOTONES
        # ======================
        self.btn_agregar = QPushButton("Agregar")
        self.btn_agregar.clicked.connect(self.agregar)

        self.btn_eliminar = QPushButton("Eliminar")
        self.btn_eliminar.clicked.connect(self.eliminar)

        # ======================
        # TABLA
        # ======================
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(4)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Nombre", "Tipo", "Capacidad"
        ])

        # ======================
        # ORDEN UI
        # ======================
        layout.addWidget(titulo)
        layout.addWidget(self.input_nombre)
        layout.addWidget(self.input_tipo)
        layout.addWidget(self.input_capacidad)
        layout.addWidget(self.btn_agregar)
        layout.addWidget(self.btn_eliminar)
        layout.addWidget(self.tabla)

        self.setLayout(layout)

        self.cargar_datos()

    # ======================
    # CARGAR DATOS
    # ======================
    def cargar_datos(self):

        conn = sqlite3.connect("horarios.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM ambientes")
        datos = cursor.fetchall()

        self.tabla.setRowCount(len(datos))

        for fila, registro in enumerate(datos):
            for col, valor in enumerate(registro):
                self.tabla.setItem(fila, col, QTableWidgetItem(str(valor)))

        conn.close()

    # ======================
    # AGREGAR
    # ======================
    def agregar(self):

        conn = sqlite3.connect("horarios.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO ambientes(nombre, tipo, capacidad)
            VALUES (?, ?, ?)
        """, (
            self.input_nombre.text(),
            self.input_tipo.text(),
            self.input_capacidad.text()
        ))

        conn.commit()
        conn.close()

        self.cargar_datos()

    # ======================
    # ELIMINAR
    # ======================
    def eliminar(self):

        fila = self.tabla.currentRow()

        if fila == -1:
            return

        ambiente_id = self.tabla.item(fila, 0).text()

        conn = sqlite3.connect("horarios.db")
        cursor = conn.cursor()

        cursor.execute("DELETE FROM ambientes WHERE id = ?", (ambiente_id,))

        conn.commit()
        conn.close()

        self.cargar_datos()