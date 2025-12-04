        drop table if exists votos_mvp;
        drop table if exists partidos;
        drop table if exists jugadores;

CREATE TABLE IF NOT EXISTS jugadores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            password TEXT NOT NULL,
            goles INTEGER DEFAULT 0,
            partidos INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS partidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT NOT NULL,
            equipo_a TEXT NOT NULL,
            equipo_b TEXT NOT NULL,
            goles_a INTEGER DEFAULT 0,
            goles_b INTEGER DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS votos_mvp (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            partido_id INTEGER,
            votante TEXT,
            votado TEXT
        );

        INSERT INTO jugadores (nombre, password) VALUES
            ('Luis', "1234"), ('Miguel A.', "1234"), ('Cuqui', "1234"), ('Fran C.', "1234"), ('Fran R.', "1234"),
            ('Álvaro', "1234"), ('Pepe', "1234"), ('Miguel R.', "1234"), ('Juan Rod.', "1234"), ('Javi V.', "1234"),
            ('José M. R.', "1234"),('Alfredo', "1234"), ('José M. L.', "1234"), ('José R.', "1234"), ('Manuel R.', "1234"), 
            ('Manolo M.', "1234"), ('Isra', "1234"), ('Joaquín', "1234"), ('admin', "moros_out");

        INSERT INTO partidos (fecha, equipo_a, equipo_b) VALUES
            ('2023-10-05', 'Luis, Miguel A., Cuqui, Fran C., Fran R.', 'Álvaro, Pepe, José M. R., Joaquín, Isra');