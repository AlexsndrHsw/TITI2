import sqlite3

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QTableWidget, QTableWidgetItem,
    QPushButton, QLineEdit, QMessageBox
)


class Docentes(QWidget):

    def __init__(self):
        super().__init__()

        # ======================
        # LAYOUT PRINCIPAL
        # ======================
        layout = QVBoxLayout()

        titulo = QLabel("Gestión de Docentes")

        # ======================
        # INPUTS
        # ======================
        self.input_nombre = QLineEdit()
        self.input_nombre.setPlaceholderText("Nombre")

        self.input_especialidad = QLineEdit()
        self.input_especialidad.setPlaceholderText("Especialidad")

        self.input_horas = QLineEdit()
        self.input_horas.setPlaceholderText("Horas máximas")

        # ======================
        # BOTONES
        # ======================
        self.btn_agregar = QPushButton("Agregar")
        self.btn_editar = QPushButton("Editar")
        self.btn_eliminar = QPushButton("Eliminar")

        self.btn_agregar.clicked.connect(self.agregar)
        self.btn_editar.clicked.connect(self.editar)
        self.btn_eliminar.clicked.connect(self.eliminar)

        # ======================
        # TABLA
        # ======================
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(4)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Nombre", "Especialidad", "Horas Máx."
        ])

        self.tabla.cellClicked.connect(self.cargar_seleccion)

        # ======================
        # ORDEN UI
        # ======================
        layout.addWidget(titulo)

        layout.addWidget(self.input_nombre)
        layout.addWidget(self.input_especialidad)
        layout.addWidget(self.input_horas)

        layout.addWidget(self.btn_agregar)
        layout.addWidget(self.btn_editar)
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

        cursor.execute("SELECT * FROM docentes")
        datos = cursor.fetchall()

        self.tabla.setRowCount(len(datos))

        for fila, registro in enumerate(datos):
            for col, valor in enumerate(registro):
                self.tabla.setItem(
                    fila,
                    col,
                    QTableWidgetItem(str(valor))
                )

        conn.close()

    # ======================
    # SELECCIONAR FILA
    # ======================
    def cargar_seleccion(self, fila):

        self.input_nombre.setText(self.tabla.item(fila, 1).text())
        self.input_especialidad.setText(self.tabla.item(fila, 2).text())
        self.input_horas.setText(self.tabla.item(fila, 3).text())

    # ======================
    # AGREGAR
    # ======================
    def agregar(self):

        if not self.input_nombre.text():
            return

        conn = sqlite3.connect("horarios.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO docentes(nombre, especialidad, horas_maximas)
            VALUES (?, ?, ?)
        """, (
            self.input_nombre.text(),
            self.input_especialidad.text(),
            self.input_horas.text()
        ))

        conn.commit()
        conn.close()

        self.cargar_datos()

    # ======================
    # EDITAR
    # ======================
    def editar(self):

        fila = self.tabla.currentRow()
        if fila == -1:
            return

        docente_id = self.tabla.item(fila, 0).text()

        conn = sqlite3.connect("horarios.db")
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE docentes
            SET nombre=?, especialidad=?, horas_maximas=?
            WHERE id=?
        """, (
            self.input_nombre.text(),
            self.input_especialidad.text(),
            self.input_horas.text(),
            docente_id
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

        docente_id = self.tabla.item(fila, 0).text()

        conn = sqlite3.connect("horarios.db")
        cursor = conn.cursor()

        cursor.execute("DELETE FROM docentes WHERE id = ?", (docente_id,))

        conn.commit()
        conn.close()

        self.cargar_datos()
    def agregar(self):
        from ui.docentes_form import DocenteForm

        form = DocenteForm()
        if form.exec():
            self.cargar_datos()
    