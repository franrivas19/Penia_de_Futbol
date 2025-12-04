from flask import Flask, render_template, request
import database_connection
from flask_cors import CORS
from flask import redirect

from flask import session
from datetime import datetime


# Crear la app Flask
app = Flask(__name__)
app.secret_key = 'viva_cristo_rey_por_los_siglos_de_los_siglos'  # Cambia esto por una clave secreta segura

# Habilitar CORS
CORS(app)

def ordenar_jugadores(jugadores):
    """Ordena los jugadores por goles (desc) y partidos (asc)."""
    return sorted(jugadores, key=lambda x: (-x['goles'], x['partidos']))


database_connection.get_connection()  # Conectar a la base de datos
jugadores = database_connection.get_jugadores()
ordenar_jugadores(jugadores)
partido = database_connection.get_ultimo_partido()
database_connection.close_connection()  # Cerrar la conexión a la base de datos
#print("Jugadores cargados:", jugadores)  # Depuración  




from datetime import datetime, time

@app.route('/votar_mvp', methods=['POST'])
def votar_mvp():
    if 'user' not in session:
        return "No autenticado", 403
    usuario = session['user']
    partido_id = 1  # Ajusta según tu lógica de partidos
    mvp = request.form.get('mvp')
    if not mvp or mvp == usuario:
        return "Voto inválido", 400
    if database_connection.ya_ha_votado(partido_id, usuario):
        return "Ya has votado", 400
    database_connection.guardar_voto_mvp(partido_id, usuario, mvp)
    return redirect('/')

@app.route('/')
def index():
    jugadores = database_connection.get_jugadores()
    partido = database_connection.get_ultimo_partido()
    usuario_actual = session.get('user')
    jugadores_partido = partido['equipo_a'] + partido['equipo_b']
    partido_id = 1  # Ajusta según tu lógica
    # Lógica para permitir votar solo a jugadores del partido y en horario permitido
    puede_votar = usuario_actual in [j['nombre'] for j in jugadores_partido] and not database_connection.ya_ha_votado(partido_id, usuario_actual) if usuario_actual else False
    ahora = datetime.now().time()
    dia_ahora = datetime.now().weekday()  # Lunes=0, Domingo=6
    # La votación está abierta desde el jueves a las 22:00 hasta el viernes a las 20:59
    if dia_ahora == 3:  # Jueves
        votacion_abierta = ahora >= time(22,0)
    elif dia_ahora == 4:  # Viernes
        votacion_abierta = ahora <= time(20,59)
    else:
        votacion_abierta = False
    #votacion_abierta = (time(22,0) <= ahora or ahora <= time(20,59))  # Jueves 22:00 a Viernes 20:59
    #votacion_abierta = True  # Desactivar restricción horaria para pruebas
    votos_mvp = database_connection.obtener_votos_mvp(partido_id)
    #print ("user:", usuario_actual, "-puede_votar:", puede_votar, "votacion_abierta:", votacion_abierta)  # Depuración
    #print ("partido:", partido)  # Depuración
    print("Puede votar:", puede_votar, "Votación abierta:", votacion_abierta)  # Depuración
    return render_template(
        'index.html',
        jugadores=jugadores,
        partido=partido,
        user=usuario_actual,
        puede_votar=puede_votar,
        votacion_abierta=votacion_abierta,
        jugadores_partido=jugadores_partido,
        usuario_actual=usuario_actual,
        votos_mvp=votos_mvp
    )


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        success = database_connection.comprobar_usuario(username, password)
        if not success:
            return render_template('login.html', error="Credenciales incorrectas.")
        # Iniciar sesión usando Flask sessions
        session['user'] = username
        jugadores = database_connection.get_jugadores()
        partido = database_connection.get_ultimo_partido()
        
        return redirect('/')
    
    # Aquí va la lógica de login
    return render_template('login.html')


@app.route('/logout')
def logout():
    # Cierre de sesión
    session.pop('user', None)
    return redirect('/')

@app.route('/add_player', methods=['GET', 'POST'])
def add_player():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        if nombre:
            # Añadir el nuevo jugador a la base de datos
            success= database_connection.add_jugador(nombre)
            if success:
                return admin()
        else:
            return render_template('add_player.html', error="El nombre no puede estar vacío.")
    return render_template('add_player.html')

@app.route('/add_match', methods=['GET', 'POST'])
def add_match():
    if request.method == 'POST':
        # Obtener los jugadores seleccionados (IDs)
        jugadores_partido_ids = request.form.getlist('jugadores')
        # Obtener los nombres de los jugadores a partir de sus IDs
        jugadores_partido = [jugador['nombre'] for jugador in jugadores if str(jugador['id']) in jugadores_partido_ids]
        # Obtener los goles de cada jugador seleccionado
        goles_jugador = {}
        for jugador_id in jugadores_partido_ids:
            goles = int(request.form.get(f'goles_{jugador_id}', 0))
            # Buscar el nombre del jugador por ID
            nombre = next((jugador['nombre'] for jugador in jugadores if str(jugador['id']) == jugador_id), None)
            if nombre:
                goles_jugador[nombre] = goles
        # Actualizar la base de datos con los datos del partido
        database_connection.actualizar_estadisticas(jugadores_partido, goles_jugador)
        jugadores = database_connection.get_jugadores()
        partido = database_connection.get_ultimo_partido()
        return redirect('/admin')
    return render_template('add_match.html', jugadores=jugadores)


@app.route('/manage_users', methods=['GET'])
def manage_users():
    if 'user' not in session or session['user'] != 'admin':
        return "Acceso denegado", 403
    # Obtener todos los usuarios de la base de datos
    users = database_connection.get_jugadores()
    year = datetime.now().year
    return render_template('manage_users.html', users=users, year=year)

@app.route('/update_user/<int:user_id>', methods=['POST'])
def update_user(user_id):
    if 'user' not in session or session['user'] != 'admin':
        return "Acceso denegado", 403

    # Obtener los datos del formulario
    name = request.form.get('name')
    goals = request.form.get('goals')
    partidos = request.form.get('partidos')
    new_name = request.form.get('new_name')
    new_password = request.form.get('new_password')

    # Solo actualiza los campos que no están en blanco
    update_data = {}
    if name:
        update_data['nombre'] = name
    if goals is not None and goals != '':
        update_data['goles'] = int(goals)
    if partidos is not None and partidos != '':
        update_data['partidos'] = int(partidos)
    if new_name:
        update_data['nombew'] = new_name
    if new_password:
        update_data['password'] = new_password

    if update_data:
        database_connection.actualizar_usuario(user_id, update_data)

    return ('', 204)  # Sin contenido, la página se recarga por el formulario

@app.route('/admin')
def admin():
    if 'user' not in session or session['user'] != 'admin':
        return "Acceso denegado", 403
    return render_template('admin.html')


@app.route('/favicon.ico')
def favicon():
    return app.send_static_file('icon.png')

@app.route('/service-worker.js')
def service_worker():
    response = app.send_static_file('service-worker.js')
    response.headers['Content-Type'] = 'application/javascript'
    return response

@app.route("/ultimo-partido")
def ultimo_partido():
    equipo_a = [
        {"inicial": "Luis", "x": 46, "y": 5},
        {"inicial": "Migue", "x": 12, "y": 35},
        {"inicial": "Cuqui", "x": 80, "y": 35},
        {"inicial": "Fran C.", "x": 46, "y": 62},
        {"inicial": "Fran R.", "x": 46, "y": 90},
    ]
    equipo_b = [
        {"inicial": "Isra", "x": 46, "y": 10},
        {"inicial": "Joaquín", "x": 12, "y": 35},
        {"inicial": "José M.", "x": 80, "y": 35},
        {"inicial": "Álvaro", "x": 46, "y": 62},
        {"inicial": "Pepe", "x": 46, "y": 90},
    ]
    return render_template("campo.html", equipo_a=equipo_a, equipo_b=equipo_b)






""" if __name__ == '__main__':
    app.run(ssl_context='adhoc') """
    
"""if __name__ == "__main__":
    app.run(ssl_context='adhoc')  # Esto generará un certificado SSL temporal para pruebas"""

"""if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, ssl_context='adhoc')  # Habilita el acceso desde otros dispositivos"""
    
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, ssl_context='adhoc')  # Habilita el acceso desde otros dispositivos

