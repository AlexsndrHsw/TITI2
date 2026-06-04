import sys

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QStackedWidget,
    QMessageBox,
    QFileDialog
)

from ui.inicio import Inicio
from ui.cursos import Cursos
from ui.docentes import Docentes
from ui.ambientes import Ambientes
from ui.horarios import Horarios
from ui.asignaciones import Asignaciones
from ui.reportes import Reportes
from ui.carga_docente import CargaDocente
from ui.importador_horario import importar_csv

from asignador import generar_asignaciones

from database import (
    crear_bd,
    insertar_cursos_iniciales,
    insertar_docentes_iniciales,
    insertar_ambientes_iniciales,
    insertar_horarios_prueba,
    insertar_relaciones_docente_curso,
    insertar_disponibilidad_inicial,
)


class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Sistema de Horarios Académicos")
        self.resize(1200, 700)

        # =========================
        # CENTRAL
        # =========================
        central = QWidget()
        self.setCentralWidget(central)

        layout_principal = QHBoxLayout()

        # =========================
        # MENÚ
        # =========================
        menu = QVBoxLayout()

        btn_inicio = QPushButton("🏠 Inicio")
        btn_docentes = QPushButton("👨‍🏫 Docentes")
        btn_cursos = QPushButton("📚 Cursos")
        btn_ambientes = QPushButton("🏫 Ambientes")
        btn_horarios = QPushButton("📅 Horarios")
        btn_asignaciones = QPushButton("⚙ Asignaciones")
        btn_reportes = QPushButton("📄 Reportes")
        btn_carga = QPushButton("📊 Carga Docente")
        btn_generar = QPushButton("⚡ Generar Horario")

        menu.addWidget(btn_inicio)
        menu.addWidget(btn_docentes)
        menu.addWidget(btn_cursos)
        menu.addWidget(btn_ambientes)
        menu.addWidget(btn_horarios)
        menu.addWidget(btn_asignaciones)
        menu.addWidget(btn_reportes)
        menu.addWidget(btn_carga)
        menu.addWidget(btn_generar)

        menu.addStretch()

        # =========================
        # STACK DE PÁGINAS
        # =========================
        self.paginas = QStackedWidget()

        self.inicio = Inicio()
        self.cursos = Cursos()
        self.docentes = Docentes()
        self.ambientes = Ambientes()
        self.horarios = Horarios()
        self.asignaciones = Asignaciones()
        self.reportes = Reportes()
        self.carga_docente = CargaDocente()

        self.paginas.addWidget(self.inicio)
        self.paginas.addWidget(self.cursos)
        self.paginas.addWidget(self.docentes)
        self.paginas.addWidget(self.ambientes)
        self.paginas.addWidget(self.horarios)
        self.paginas.addWidget(self.asignaciones)
        self.paginas.addWidget(self.reportes)
        self.paginas.addWidget(self.carga_docente)

        # =========================
        # NAVEGACIÓN
        # =========================
        btn_inicio.clicked.connect(lambda: self.paginas.setCurrentWidget(self.inicio))
        btn_docentes.clicked.connect(lambda: self.paginas.setCurrentWidget(self.docentes))
        btn_cursos.clicked.connect(lambda: self.paginas.setCurrentWidget(self.cursos))
        btn_ambientes.clicked.connect(lambda: self.paginas.setCurrentWidget(self.ambientes))
        btn_horarios.clicked.connect(lambda: self.paginas.setCurrentWidget(self.horarios))
        btn_asignaciones.clicked.connect(lambda: self.paginas.setCurrentWidget(self.asignaciones))
        btn_reportes.clicked.connect(lambda: self.paginas.setCurrentWidget(self.reportes))
        btn_carga.clicked.connect(lambda: self.paginas.setCurrentWidget(self.carga_docente))

        # =========================
        # GENERAR HORARIO (CONTROLADO)
        # =========================
        btn_generar.clicked.connect(self.ejecutar_asignador)

        # =========================
        # LAYOUT FINAL
        # =========================
        layout_principal.addLayout(menu, 1)
        layout_principal.addWidget(self.paginas, 5)

        central.setLayout(layout_principal)

    # =========================
    # ASIGNADOR CONTROLADO
    # =========================
    def ejecutar_asignador(self):

        respuesta = QMessageBox.question(
            self,
            "Generar Horario",
            "¿Deseas generar las asignaciones nuevamente?\nEsto reemplazará las actuales.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.No:
            return

        generar_asignaciones()

        # refrescar vistas
        self.asignaciones.cargar_datos()
        self.reportes.cargar_reportes()

        QMessageBox.information(
            self,
            "Listo",
            "Horario generado correctamente"
        )
    def importar_horario(self):

        ruta, _ = QFileDialog.getOpenFileName(
            self,
            "Importar Horario",
            "",
            "CSV (*.csv)"
        )

        if not ruta:
            return

        filas = importar_csv(ruta)

        QMessageBox.information(
            self,
            "Importación completa",
            f"Se importaron {filas} registros"
        )

        # 🔴 MARCAR SISTEMA COMO DESACTUALIZADO
        self.asignaciones.cargar_datos()
        self.reportes.cargar_reportes()

# =========================
# BASE DE DATOS (INICIAL SOLO 1 VEZ REALMENTE)
# =========================
crear_bd()

insertar_cursos_iniciales()
insertar_docentes_iniciales()
insertar_ambientes_iniciales()
insertar_relaciones_docente_curso()
insertar_disponibilidad_inicial()

# =========================
# APP
# =========================
if __name__ == "__main__":

    app = QApplication(sys.argv)

    ventana = VentanaPrincipal()
    ventana.show()

    sys.exit(app.exec())