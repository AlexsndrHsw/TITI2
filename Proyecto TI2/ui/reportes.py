from openpyxl import Workbook
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
    QComboBox,
    QMessageBox,
    QFileDialog
)

import sqlite3


class Reportes(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        # ======================
        # TITULO
        # ======================
        titulo = QLabel("Reportes Académicos")

        # ======================
        # OPCIONES
        # ======================
        self.combo_reporte = QComboBox()
        self.combo_reporte.addItems([
            "Horario Final",
            "Carga Docente",
            "Uso de Ambientes",
            "Conflictos"
        ])

        self.combo_formato = QComboBox()
        self.combo_formato.addItems([
            "Excel",
            "PDF"
        ])

        self.btn_generar = QPushButton("Generar Reporte")
        self.btn_generar.clicked.connect(self.generar_reporte)

        # ======================
        # TABLAS
        # ======================
        self.tabla_docentes = QTableWidget()
        self.tabla_docentes.setColumnCount(2)
        self.tabla_docentes.setHorizontalHeaderLabels([
            "Docente",
            "Cursos Asignados"
        ])

        self.tabla_ambientes = QTableWidget()
        self.tabla_ambientes.setColumnCount(2)
        self.tabla_ambientes.setHorizontalHeaderLabels([
            "Ambiente",
            "Veces Utilizado"
        ])

        # ======================
        # LAYOUT
        # ======================
        layout.addWidget(titulo)
        layout.addWidget(QLabel("Tipo de Reporte"))
        layout.addWidget(self.combo_reporte)

        layout.addWidget(QLabel("Formato"))
        layout.addWidget(self.combo_formato)

        layout.addWidget(self.btn_generar)

        layout.addWidget(QLabel("Carga de Docentes"))
        layout.addWidget(self.tabla_docentes)

        layout.addWidget(QLabel("Uso de Ambientes"))
        layout.addWidget(self.tabla_ambientes)

        self.setLayout(layout)

        self.cargar_reportes()

    # ======================
    # CARGA TABLAS
    # ======================
    def cargar_reportes(self):

        conn = sqlite3.connect("horarios.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT d.nombre, COUNT(a.id)
            FROM docentes d
            LEFT JOIN asignaciones a ON d.id = a.docente_id
            GROUP BY d.id
            ORDER BY COUNT(a.id) DESC
        """)

        docentes = cursor.fetchall()
        self.tabla_docentes.setRowCount(len(docentes))

        for fila, registro in enumerate(docentes):
            for col, valor in enumerate(registro):
                self.tabla_docentes.setItem(
                    fila, col, QTableWidgetItem(str(valor))
                )

        cursor.execute("""
            SELECT am.nombre, COUNT(a.id)
            FROM ambientes am
            LEFT JOIN asignaciones a ON am.id = a.ambiente_id
            GROUP BY am.id
            ORDER BY COUNT(a.id) DESC
        """)

        ambientes = cursor.fetchall()
        self.tabla_ambientes.setRowCount(len(ambientes))

        for fila, registro in enumerate(ambientes):
            for col, valor in enumerate(registro):
                self.tabla_ambientes.setItem(
                    fila, col, QTableWidgetItem(str(valor))
                )

        conn.close()

    # ======================
    # GENERAR REPORTE
    # ======================
    def generar_reporte(self):

        reporte = self.combo_reporte.currentText()
        formato = self.combo_formato.currentText()

        conn = sqlite3.connect("horarios.db")
        cursor = conn.cursor()

        # ======================
        # HORARIO FINAL (CORRECTO)
        # ======================
        if reporte == "Horario Final":

            cursor.execute("""
                SELECT
                    c.nombre,
                    d.nombre,
                    a.nombre,
                    ag.dia,
                    ag.hora_inicio || ' - ' || ag.hora_fin,
                    ag.estado
                FROM asignaciones ag
                JOIN cursos c ON ag.curso_id = c.id
                JOIN docentes d ON ag.docente_id = d.id
                JOIN ambientes a ON ag.ambiente_id = a.id
                ORDER BY ag.dia, ag.hora_inicio
            """)

            datos = cursor.fetchall()
            conn.close()

            data = [
                ["Curso", "Docente", "Ambiente", "Día", "Horario", "Estado"]
            ] + [list(r) for r in datos]

        # ======================
        # OTROS REPORTES
        # ======================
        elif reporte == "Carga Docente":
            data = self.obtener_datos_tabla(self.tabla_docentes)
            conn.close()

        elif reporte == "Uso de Ambientes":
            data = self.obtener_datos_tabla(self.tabla_ambientes)
            conn.close()

        elif reporte == "Conflictos":
            conn.close()
            self.reporte_conflictos()
            return

        else:
            conn.close()
            QMessageBox.warning(self, "Error", "Reporte no implementado")
            return

        # ======================
        # EXPORTACIÓN
        # ======================
        ruta, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar Reporte",
            "",
            "Excel (*.xlsx);;PDF (*.pdf)"
        )

        if not ruta:
            return

        if formato == "Excel":
            if not ruta.endswith(".xlsx"):
                ruta += ".xlsx"
            self.exportar_excel(data, ruta)

        elif formato == "PDF":
            if not ruta.endswith(".pdf"):
                ruta += ".pdf"
            self.exportar_pdf(data, ruta)

        QMessageBox.information(self, "Éxito", "Reporte generado correctamente")

    # ======================
    # UTILIDAD TABLA
    # ======================
    def obtener_datos_tabla(self, tabla):

        headers = []
        for col in range(tabla.columnCount()):
            item = tabla.horizontalHeaderItem(col)
            headers.append(item.text() if item else f"Col {col}")

        data = [headers]

        for fila in range(tabla.rowCount()):
            row = []
            for col in range(tabla.columnCount()):
                item = tabla.item(fila, col)
                row.append(item.text() if item else "")
            data.append(row)

        return data

    # ======================
    # EXCEL
    # ======================
    def exportar_excel(self, data, ruta):

        wb = Workbook()
        ws = wb.active

        for row in data:
            ws.append(row)

        wb.save(ruta)

    # ======================
    # PDF
    # ======================
    def exportar_pdf(self, data, ruta):

        pdf = SimpleDocTemplate(ruta)
        table = Table(data)

        style = TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ])

        table.setStyle(style)
        pdf.build([table])

    # ======================
    # CONFLICTOS
    # ======================
    def reporte_conflictos(self):

        conn = sqlite3.connect("horarios.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                a1.curso_id,
                d1.nombre,
                am1.nombre,
                a1.dia,
                a1.hora_inicio,
                a1.hora_fin,
                a2.curso_id,
                d2.nombre,
                am2.nombre,
                a2.hora_inicio,
                a2.hora_fin
            FROM asignaciones a1
            JOIN asignaciones a2
                ON a1.id < a2.id
                AND a1.dia = a2.dia
            JOIN docentes d1 ON a1.docente_id = d1.id
            JOIN docentes d2 ON a2.docente_id = d2.id
            JOIN ambientes am1 ON a1.ambiente_id = am1.id
            JOIN ambientes am2 ON a2.ambiente_id = am2.id
            WHERE
            (
                a1.docente_id = a2.docente_id
                OR a1.ambiente_id = a2.ambiente_id
            )
            AND (
                a1.hora_inicio < a2.hora_fin
                AND a2.hora_inicio < a1.hora_fin
            )
        """)

        datos = cursor.fetchall()
        conn.close()

        if not datos:
            QMessageBox.information(self, "OK", "No hay conflictos")
            return

        headers = [
            "Curso1", "Docente1", "Ambiente1", "Día",
            "Inicio1", "Fin1",
            "Curso2", "Docente2", "Ambiente2", "Inicio2", "Fin2"
        ]

        data = [headers] + [list(r) for r in datos]

        QMessageBox.information(self, "Conflictos", f"Se encontraron {len(datos)} conflictos")

        ruta, _ = QFileDialog.getSaveFileName(
            self, "Guardar conflictos", "", "Excel (*.xlsx);;PDF (*.pdf)"
        )

        if not ruta:
            return

        if ruta.endswith(".pdf"):
            self.exportar_pdf(data, ruta)
        else:
            if not ruta.endswith(".xlsx"):
                ruta += ".xlsx"
            self.exportar_excel(data, ruta)