from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout


class Inicio(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        titulo = QLabel(
            "Sistema Inteligente de Horarios Académicos"
        )

        titulo.setStyleSheet("""
            font-size:24px;
            font-weight:bold;
        """)

        layout.addWidget(titulo)

        self.setLayout(layout)