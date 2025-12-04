import sqlite3

# Creo la base de datos y la tabla si no existen
def initialize_database(db_path='database.db'):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jugadores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            goles INTEGER DEFAULT 0,
            partidos INTEGER DEFAULT 0
        )
    ''')
    # Tabla partidos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS partidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT NOT NULL,
            equipo_a TEXT NOT NULL,
            equipo_b TEXT NOT NULL,
            goles_a INTEGER DEFAULT 0,
            goles_b INTEGER DEFAULT 0
        )
    ''')
    # Tabla votos_mvp
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS votos_mvp (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            partido_id INTEGER,
            votante TEXT,
            votado TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_connection(db_path='database.db'):
    """Establece y retorna una conexión a la base de datos SQLite3."""
    if not db_path:
        initialize_database(db_path)
    conn = sqlite3.connect(db_path)
    return conn


def get_jugadores():
    """Obtiene la lista de jugadores desde la base de datos."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM jugadores")
    jugadores = []
    for row in cursor.fetchall():
        jugadores.append({
            "id": row[0],
            "nombre": row[1],
            "goles": row[3],
            "partidos": row[4]
        })
    conn.close()
    # Quitamos el jugador admin de la lista
    jugadores = [jugador for jugador in jugadores if jugador['nombre'] != 'admin']
    return jugadores


def add_jugador(nombre):
    """Añade un nuevo jugador a la base de datos."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO jugadores (nombre, password) VALUES (?,?)", (nombre, "1234"))
    conn.commit()
    conn.close()
    return True


def comprobar_usuario(username, password):
    """Comprueba si las credenciales del usuario son correctas."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM jugadores WHERE nombre=? AND password=?", (username, password))
    user = cursor.fetchone()
    conn.close()
    return user is not None


def actualizar_estadisticas(jugadores_partido, goles_jugador):
    """Actualiza las estadísticas de los jugadores después de un partido."""
    conn = get_connection()
    cursor = conn.cursor()
    for jugador in jugadores_partido:
        goles = goles_jugador.get(jugador, 0)
        cursor.execute("""
            UPDATE jugadores
            SET goles = goles + ?, partidos = partidos + 1
            WHERE nombre = ?
        """, (goles, jugador))
    conn.commit()
    conn.close()
    return True


def actualizar_usuario(user_id, update_data):
    """
    Actualiza los campos del usuario especificados en update_data.
    user_id: id del usuario a actualizar.
    update_data: diccionario con los campos a actualizar.
    """
    if not update_data:
        return False

    conn = get_connection()
    cursor = conn.cursor()

    # Construir la consulta dinámicamente
    fields = []
    values = []
    for key, value in update_data.items():
        fields.append(f"{key} = ?")
        values.append(value)
    values.append(user_id)

    sql = f"UPDATE jugadores SET {', '.join(fields)} WHERE id = ?"
    cursor.execute(sql, values)
    conn.commit()
    conn.close()
    return True


def close_connection(db_path="database.db"):
    """Cierra la conexión a la base de datos."""
    conn = get_connection(db_path)
    if conn:
        conn.close()
        print("Conexión a la base de datos cerrada.")
    else:
        print("No hay conexión abierta a la base de datos.")
        
        
        
def get_ultimo_partido():
    """Obtiene los datos del último partido desde la base de datos."""
    """     # Datos fijos de ejemplo para equipo_a y equipo_b
    equipo_a = [
        {"inicial": "Luis", "x": 46, "y": 5},
        {"inicial": "Miguel A.", "x": 12, "y": 35},
        {"inicial": "Cuqui", "x": 80, "y": 35},
        {"inicial": "Fran C.", "x": 46, "y": 62},
        {"inicial": "Fran R.", "x": 46, "y": 90},
    ]
    equipo_b = [
        {"inicial": "Isra", "x": 46, "y": 5},
        {"inicial": "Joaquín", "x": 12, "y": 35},
        {"inicial": "José M.", "x": 80, "y": 35},
        {"inicial": "Álvaro", "x": 46, "y": 62},
        {"inicial": "Pepe", "x": 46, "y": 90},
    ] """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM partidos ORDER BY id DESC LIMIT 1")
    partido = cursor.fetchone()
    conn.close()
    equipo_a, equipo_b = transformar_equipos_db_a_lista(partido[2], partido[3], get_connection()) if partido else ([], [])
    equipos_partido = {
        "equipo_a": equipo_a,
        "equipo_b": equipo_b
    }
    return equipos_partido


def transformar_equipos_db_a_lista(equipo_a_db, equipo_b_db, connection):
    """Transforma los datos de los equipos desde la base de datos a listas de diccionarios."""
    cursor = connection.cursor()
    def transformar_equipo(equipo_db, cursor=cursor):
        equipo = []
        coordenadas = [(46, 5), (12, 35), (80, 35), (46, 62), (46, 90)]
        nombres_jugadores = equipo_db.split(',')
        for nombre in nombres_jugadores:
            # Quitamos espacios en blanco antes del nombre
            nombre = nombre.strip()
            x, y = coordenadas[len(equipo) % len(coordenadas)]
            equipo.append({
                "nombre": nombre,
                "x": int(x),
                "y": int(y)
            })
        return equipo

    equipo_a = transformar_equipo(equipo_a_db)
    equipo_b = transformar_equipo(equipo_b_db)
    return equipo_a, equipo_b


def guardar_voto_mvp(partido_id, votante, votado):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO votos_mvp (partido_id, votante, votado) VALUES (?, ?, ?)", (partido_id, votante, votado))
    conn.commit()
    conn.close()

def ya_ha_votado(partido_id, votante):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM votos_mvp WHERE partido_id=? AND votante=?", (partido_id, votante))
    result = cursor.fetchone()
    conn.close()
    return result is not None

def obtener_votos_mvp(partido_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT votado, COUNT(*) FROM votos_mvp WHERE partido_id=? GROUP BY votado", (partido_id,))
    votos = dict(cursor.fetchall())
    conn.close()
    return votos