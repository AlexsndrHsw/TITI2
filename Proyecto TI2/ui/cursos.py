from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QTableWidget, QTableWidgetItem,
    QPushButton, QLineEdit, QMessageBox
)

import sqlite3


class Cursos(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        titulo = QLabel("Gestión de Cursos")

        self.input_nombre = QLineEdit()
        self.input_nombre.setPlaceholderText("Nombre del curso")

        self.input_tipo = QLineEdit()
        self.input_tipo.setPlaceholderText("Tipo")

        self.btn_agregar = QPushButton("Agregar")
        self.btn_eliminar = QPushButton("Eliminar seleccionado")

        self.btn_agregar.clicked.connect(self.agregar)
        self.btn_eliminar.clicked.connect(self.eliminar)

        self.tabla = QTableWidget()
        self.tabla.setColumnCount(3)
        self.tabla.setHorizontalHeaderLabels(["ID", "Curso", "Tipo"])

        layout.addWidget(titulo)
        layout.addWidget(self.input_nombre)
        layout.addWidget(self.input_tipo)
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

        cursor.execute("SELECT * FROM cursos")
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

        nombre = self.input_nombre.text().strip()
        tipo = self.input_tipo.text().strip()

        if not nombre:
            QMessageBox.warning(self, "Error", "El nombre es obligatorio")
            return

        try:
            conn = sqlite3.connect("horarios.db")
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO cursos(nombre, tipo)
                VALUES (?, ?)
            """, (nombre, tipo))

            conn.commit()
            conn.close()

            self.input_nombre.clear()
            self.input_tipo.clear()

            self.cargar_datos()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # ======================
    # ELIMINAR
    # ======================
    def eliminar(self):

        fila = self.tabla.currentRow()

        if fila == -1:
            QMessageBox.warning(self, "Error", "Selecciona un curso")
            return

        curso_id = self.tabla.item(fila, 0).text()

        try:
            conn = sqlite3.connect("horarios.db")
            cursor = conn.cursor()

            cursor.execute("DELETE FROM cursos WHERE id = ?", (curso_id,))

            conn.commit()
            conn.close()

            self.cargar_datos()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))