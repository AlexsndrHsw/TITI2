from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QLineEdit,
    QPushButton, QLabel, QMessageBox
)
import sqlite3


class CursoForm(QDialog):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Curso")

        layout = QVBoxLayout()

        self.nombre = QLineEdit()
        self.nombre.setPlaceholderText("Nombre del curso")

        self.tipo = QLineEdit()
        self.tipo.setPlaceholderText("Tipo (Salón / Laboratorio / Mixto)")

        btn = QPushButton("Guardar")
        btn.clicked.connect(self.guardar)

        layout.addWidget(QLabel("Datos del curso"))
        layout.addWidget(self.nombre)
        layout.addWidget(self.tipo)
        layout.addWidget(btn)

        self.setLayout(layout)

    def guardar(self):
        try:
            if not self.nombre.text():
                QMessageBox.warning(self, "Error", "Nombre requerido")
                return

            conn = sqlite3.connect("horarios.db")
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO cursos(nombre, tipo)
                VALUES (?, ?)
            """, (
                self.nombre.text(),
                self.tipo.text()
            ))

            conn.commit()
            conn.close()

            self.accept()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))