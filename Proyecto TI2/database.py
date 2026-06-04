import sqlite3

DB_NAME = "horarios.db"


def conectar():
    return sqlite3.connect(DB_NAME)


def crear_bd():

    conn = conectar()
    cursor = conn.cursor()

    # =========================
    # TABLA DOCENTES
    # =========================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS docentes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT UNIQUE NOT NULL,
        especialidad TEXT,
        horas_maximas INTEGER
    )
    """)

    # =========================
    # TABLA DISPONIBILIDAD DOCENTE
    # =========================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS disponibilidad_docente(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    docente_id INTEGER,
    dia TEXT,
    hora_inicio TEXT,
    hora_fin TEXT,

    UNIQUE(
        docente_id,
        dia,
        hora_inicio,
        hora_fin
    ),

    FOREIGN KEY(docente_id) REFERENCES docentes(id)
    )
    """)

    # =========================
    # TABLA CURSOS
    # =========================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cursos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT UNIQUE NOT NULL,
        tipo TEXT NOT NULL
    )
    """)

    # =========================
    # TABLA AMBIENTES
    # =========================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ambientes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT UNIQUE NOT NULL,
        tipo TEXT NOT NULL,
        capacidad INTEGER
    )
    """)

    # =========================
    # TABLA HORARIOS CENTRAL
    # =========================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS horarios_central(
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        curso_id INTEGER,
        dia TEXT,
        hora_inicio TEXT,
        hora_fin TEXT,

        turno TEXT,
        horas_pedagogicas INTEGER,

        ambiente_requerido TEXT NOT NULL,

        FOREIGN KEY(curso_id) REFERENCES cursos(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS docente_curso(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    docente_id INTEGER,
    curso_id INTEGER,

    UNIQUE(docente_id, curso_id),

    FOREIGN KEY(docente_id) REFERENCES docentes(id),
    FOREIGN KEY(curso_id) REFERENCES cursos(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS asignaciones(
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    curso_id INTEGER,
    docente_id INTEGER,
    ambiente_id INTEGER,

    dia TEXT,
    hora_inicio TEXT,
    hora_fin TEXT,

    estado TEXT,

    FOREIGN KEY(curso_id) REFERENCES cursos(id),
    FOREIGN KEY(docente_id) REFERENCES docentes(id),
    FOREIGN KEY(ambiente_id) REFERENCES ambientes(id)
    )
    """)
    

    conn.commit()
    conn.close()

#////////////////////////////////////////
#////////////////////////////////////////
def insertar_cursos_iniciales():

    conn = conectar()
    cursor = conn.cursor()

    cursos = [
        ("Algoritmos y Estructura de Datos II", "Laboratorio Computo"),
        ("Física II", "Mixto"),
        ("Estadística y Probabilidades II", "Salón"),
        ("Microeconomía", "Salón"),
        ("Tecnología de Información II", "Laboratorio Computo")
    ]

    for curso in cursos:
        cursor.execute("""
        INSERT OR IGNORE INTO cursos(nombre, tipo)
        VALUES (?, ?)
        """, curso)

    conn.commit()
    conn.close()

#////////////////////////////////////////
#////////////////////////////////////////
def insertar_docentes_iniciales():

    conn = conectar()
    cursor = conn.cursor()

    docentes = [
        ("Carlos Mendoza", "Algoritmos", 20),
        ("Ana Torres", "Física", 20),
        ("Javier Rojas", "Estadística", 20),
        ("Patricia Gómez", "Microeconomía", 20),
        ("Luis Herrera", "Tecnología de Información", 20),
        ("Diego Castro", "Algoritmos", 20),
        ("Rosa Paredes", "Física", 20),
        ("Miguel Salas", "Estadística", 20),
        ("Sandra Vargas", "Tecnología de Información", 20),
        ("Fernando Ruiz", "Microeconomía", 20)
    ]

    for docente in docentes:
        cursor.execute("""
        INSERT OR IGNORE INTO docentes
        (nombre, especialidad, horas_maximas)
        VALUES (?, ?, ?)
        """, docente)

    conn.commit()
    conn.close()
    
#////////////////////////////////////////
#////////////////////////////////////////
def insertar_ambientes_iniciales():

    conn = conectar()
    cursor = conn.cursor()

    ambientes = [
        ("A101", "Salon", 40),
        ("A102", "Salon", 40),
        ("A103", "Salon", 40),
        ("A104", "Salon", 40),

        ("LAB-C01", "Laboratorio Computo", 24),
        ("LAB-C02", "Laboratorio Computo", 24),

        ("LAB-F01", "Laboratorio Fisica", 24),
        ("LAB-F02", "Laboratorio Fisica", 24)
    ]

    for ambiente in ambientes:
        cursor.execute("""
        INSERT OR IGNORE INTO ambientes
        (nombre, tipo, capacidad)
        VALUES (?, ?, ?)
        """, ambiente)

    conn.commit()
    conn.close()

#////////////////////////////////////////
#////////////////////////////////////////
def insertar_horarios_prueba():

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM horarios_central
    """)

    horarios = [

        (
            1,
            "Lunes",
            "15:30",
            "17:45",
            "Tarde",
            3,
            "Laboratorio Computo"
        ),

        (
            2,
            "Miércoles",
            "09:30",
            "11:45",
            "Mañana",
            3,
            "Laboratorio Fisica"
        ),

        (
            3,
            "Martes",
            "07:15",
            "09:30",
            "Mañana",
            3,
            "Salon"
        ),

        (
            4,
            "Jueves",
            "14:00",
            "16:15",
            "Tarde",
            3,
            "Salon"
        ),

        (
            5,
            "Viernes",
            "07:15",
            "09:30",
            "Mañana",
            3,
            "Laboratorio Computo"
        )

    ]

    for horario in horarios:

        cursor.execute("""
        INSERT INTO horarios_central(
            curso_id,
            dia,
            hora_inicio,
            hora_fin,
            turno,
            horas_pedagogicas,
            ambiente_requerido
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, horario)

    conn.commit()
    conn.close()
    
#////////////////////////////////////////
#////////////////////////////////////////
def insertar_relaciones_docente_curso():

    conn = conectar()
    cursor = conn.cursor()

    relaciones = [

        # Carlos Mendoza
        (1, 1),
        (1, 5),

        # Ana Torres
        (2, 2),

        # Javier Rojas
        (3, 3),

        # Patricia Gómez
        (4, 4),

        # Luis Herrera
        (5, 5),

        # Diego Castro
        (6, 1),

        # Rosa Paredes
        (7, 2),

        # Miguel Salas
        (8, 3),

        # Sandra Vargas
        (9, 5),

        # Fernando Ruiz
        (10, 4)
    ]

    for relacion in relaciones:

        cursor.execute("""
        INSERT OR IGNORE INTO docente_curso(
            docente_id,
            curso_id
        )
        VALUES (?, ?)
        """, relacion)

    conn.commit()
    conn.close()

#////////////////////////////////////////
#////////////////////////////////////////
def insertar_disponibilidad_inicial():

    conn = conectar()
    cursor = conn.cursor()

    disponibilidad = [

        # Carlos Mendoza
        (1, "Lunes", "07:15", "22:15"),
        (1, "Martes", "07:15", "22:15"),

        # Ana Torres
        (2, "Miércoles", "07:15", "22:15"),
        (2, "Jueves", "07:15", "22:15"),

        # Javier Rojas
        (3, "Martes", "07:15", "22:15"),

        # Patricia Gómez
        (4, "Jueves", "07:15", "22:15"),

        # Luis Herrera
        (5, "Viernes", "07:15", "22:15"),

        # Diego Castro
        (6, "Lunes", "07:15", "22:15"),
        (6, "Miércoles", "07:15", "22:15"),

        # Rosa Paredes
        (7, "Miércoles", "07:15", "22:15"),

        # Miguel Salas
        (8, "Martes", "07:15", "22:15"),

        # Sandra Vargas
        (9, "Viernes", "07:15", "22:15"),

        # Fernando Ruiz
        (10, "Jueves", "07:15", "22:15")
    ]

    for registro in disponibilidad:

        cursor.execute("""
        INSERT OR IGNORE INTO disponibilidad_docente(
            docente_id,
            dia,
            hora_inicio,
            hora_fin
        )
        VALUES (?, ?, ?, ?)
        """, registro)

    conn.commit()
    conn.close()