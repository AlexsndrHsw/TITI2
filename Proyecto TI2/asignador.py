import sqlite3

def existe_conflicto_docente(
    cursor,
    docente_id,
    dia,
    hora_inicio,
    hora_fin
):

    cursor.execute("""
    SELECT COUNT(*)
    FROM asignaciones
    WHERE docente_id = ?
    AND dia = ?
    AND (
        hora_inicio < ?
        AND hora_fin > ?
    )
    """, (
        docente_id,
        dia,
        hora_fin,
        hora_inicio
    ))

    return cursor.fetchone()[0] > 0


def existe_conflicto_ambiente(
    cursor,
    ambiente_id,
    dia,
    hora_inicio,
    hora_fin
):

    cursor.execute("""
    SELECT COUNT(*)
    FROM asignaciones
    WHERE ambiente_id = ?
    AND dia = ?
    AND (
        hora_inicio < ?
        AND hora_fin > ?
    )
    """, (
        ambiente_id,
        dia,
        hora_fin,
        hora_inicio
    ))

    return cursor.fetchone()[0] > 0
def generar_asignaciones():

    conn = sqlite3.connect("horarios.db")
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM asignaciones
    """)

    cursor.execute("""
    SELECT
        id,
        curso_id,
        dia,
        hora_inicio,
        hora_fin,
        ambiente_requerido
    FROM horarios_central
    """)

    horarios = cursor.fetchall()

    for horario in horarios:

        horario_id, curso_id, dia, inicio, fin, ambiente_requerido = horario

        # ==========================
        # DOCENTES CANDIDATOS
        # ==========================

        cursor.execute("""
        SELECT
            d.id,
            d.nombre,

            (
                SELECT COUNT(*)
                FROM asignaciones a
                WHERE a.docente_id = d.id
            ) AS carga

        FROM docentes d

        INNER JOIN docente_curso dc
            ON d.id = dc.docente_id

        WHERE dc.curso_id = ?

        ORDER BY carga ASC
        """, (curso_id,))

        candidatos = cursor.fetchall()

        docente_id = None

        for candidato in candidatos:

            id_docente = candidato[0]

            # Disponibilidad

            cursor.execute("""
            SELECT 1
            FROM disponibilidad_docente
            WHERE docente_id = ?
            AND dia = ?
            LIMIT 1
            """, (
                id_docente,
                dia
            ))

            if cursor.fetchone() is None:
                continue

            # Conflicto horario

            if existe_conflicto_docente(
                cursor,
                id_docente,
                dia,
                inicio,
                fin
            ):
                continue

            docente_id = id_docente
            break

        if docente_id is None:
            continue

        # ==========================
        # AMBIENTES COMPATIBLES
        # ==========================

        cursor.execute("""
        SELECT id
        FROM ambientes
        WHERE tipo = ?
        ORDER BY id
        """, (ambiente_requerido,))

        ambientes = cursor.fetchall()

        ambiente_id = None

        for ambiente in ambientes:

            posible_ambiente = ambiente[0]

            if existe_conflicto_ambiente(
                cursor,
                posible_ambiente,
                dia,
                inicio,
                fin
            ):
                continue

            ambiente_id = posible_ambiente
            break

        if ambiente_id is None:
            continue

        # ==========================
        # GUARDAR ASIGNACION
        # ==========================

        cursor.execute("""
        INSERT INTO asignaciones(
            curso_id,
            docente_id,
            ambiente_id,
            dia,
            hora_inicio,
            hora_fin,
            estado
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            curso_id,
            docente_id,
            ambiente_id,
            dia,
            inicio,
            fin,
            "Generado"
        ))

    conn.commit()
    conn.close()