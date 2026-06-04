from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QLineEdit,
    QPushButton, QLabel, QMessageBox
)
import sqlite3


class DocenteForm(QDialog):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Nuevo Docente")

        layout = QVBoxLayout()

        self.nombre = QLineEdit()
        self.nombre.setPlaceholderText("Nombre")

        self.especialidad = QLineEdit()
        self.especialidad.setPlaceholderText("Especialidad")

        self.horas = QLineEdit()
        self.horas.setPlaceholderText("Horas máximas")

        btn = QPushButton("Guardar")
        btn.clicked.connect(self.guardar)

        layout.addWidget(QLabel("Datos del docente"))
        layout.addWidget(self.nombre)
        layout.addWidget(self.especialidad)
        layout.addWidget(self.horas)
        layout.addWidget(btn)

        self.setLayout(layout)

    def guardar(self):
        try:
            conn = sqlite3.connect("horarios.db")
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO docentes(nombre, especialidad, horas_maximas)
                VALUES (?, ?, ?)
            """, (
                self.nombre.text(),
                self.especialidad.text(),
                int(self.horas.text())
            ))

            conn.commit()
            conn.close()

            self.accept()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))