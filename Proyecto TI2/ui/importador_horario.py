import csv
import sqlite3

def importar_csv(ruta):
    conn = sqlite3.connect("horarios.db")
    cursor = conn.cursor()

    filas = 0

    with open(ruta, newline="", encoding="utf-8") as file:
        reader = csv.reader(file)

        for row in reader:
            cursor.execute("""
                INSERT INTO horarios_central(
                    curso_id, dia, hora_inicio, hora_fin,
                    turno, horas_pedagogicas, ambiente_requerido
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, row)

            filas += 1

    conn.commit()
    conn.close()

    return filas
