
# PeñaFutbol - Aplicación Web

## Descripción

**PeñaFutbol** es una aplicación web Flask diseñada para gestionar estadísticas de jugadores, partidos y votaciones MVP en una peña futbolística. Permite registrar partidos, actualizar estadísticas de jugadores y realizar votaciones para elegir al MVP de cada encuentro.

## Características

- 📊 **Clasificación de Jugadores**: Tabla dinámica ordenada por goles y partidos jugados
- 🏆 **Votación MVP**: Sistema de votación con restricciones horarias (jueves 22:00 - viernes 20:59)
- 👥 **Gestión de Usuarios**: Panel de administración para agregar y editar jugadores
- 🎮 **Registro de Partidos**: Formulario para registrar partidos con goles por jugador
- 🔐 **Autenticación**: Sistema de login seguro con sesiones
- 📱 **Responsive Design**: Interfaz adaptada para dispositivos móviles

## Requisitos Técnicos

- Python 3.x
- Flask
- Flask-CORS
- Base de datos compatible (según `database_connection.py`)

## Instalación

```bash
# Clonar o descargar el proyecto
cd PeñaFutbol

# Instalar dependencias
pip install flask flask-cors

# Ejecutar la aplicación
python app/app.py
```

La aplicación estará disponible en `https://localhost:5000`

## Estructura del Proyecto

```
app/
├── app.py                 # Aplicación principal Flask
├── database_connection.py # Conexión y operaciones de base de datos
├── templates/            # Plantillas HTML
│   ├── index.html
│   ├── login.html
│   ├── admin.html
│   ├── add_player.html
│   ├── add_match.html
│   ├── manage_users.html
│   ├── vote_mvp.html
│   ├── campo.html
│   ├── create_model.html
│   └── voice_search.html
└── static/
    └── css/
        └── styles.css    # Estilos globales
```

## Rutas Principales

| Ruta | Método | Descripción |
|------|--------|-------------|
| `/` | GET | Página principal con clasificación y votación MVP |
| `/login` | GET, POST | Autenticación de usuarios |
| `/logout` | GET | Cierre de sesión |
| `/add_player` | GET, POST | Agregar nuevo jugador |
| `/add_match` | GET, POST | Registrar nuevo partido |
| `/admin` | GET | Panel de administración |
| `/manage_users` | GET | Gestión de usuarios |
| `/votar_mvp` | POST | Guardar votación MVP |
| `/ultimo-partido` | GET | Visualizar campo y posiciones de jugadores |

## Diseño Visual

### Paleta de Colores

- **Primario**: `#6200ea` (Púrpura)
- **Secundario**: `#04f3d7` (Cian)
- **Fondo**: `#f4f4f9` (Gris claro)
- **Texto**: `#333` (Gris oscuro)

### Capturas de Pantalla

![Página Principal](./screenshots/index.png)
![Votación MVP](./screenshots/vote_mvp.png)
![Página Principal con Sesión Iniciada](./screenshots/index_login.png)
![Panel de Administración](./screenshots/admin.png)
![Campo de Juego](./screenshots/campo.png)

## Funcionalidades Detalladas

### Clasificación
- Tabla ordenada por goles (descendente) y partidos (ascendente)
- Diseño responsivo con efectos hover
- Actualización dinámica tras cada partido

### Votación MVP
- Disponible solo para jugadores del partido actual
- Restricción horaria: jueves 22:00 a viernes 20:59
- Un voto por usuario y por partido
- Visualización de votos totales por jugador

### Administración
- Crear nuevos usuarios/jugadores
- Editar estadísticas individuales
- Registrar partidos con goles
- Selección visual de equipos

## Configuración

Modifica en `app.py`:

```python
app.secret_key = 'tu_clave_secreta_aqui'
```

## Notas de Desarrollo

- La aplicación utiliza `ssl_context='adhoc'` para HTTPS local
- Compatible con acceso desde otros dispositivos en la red
- Sesiones persistentes con Flask `session`
