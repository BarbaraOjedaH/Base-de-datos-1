import random
import psycopg2
from faker import Faker
from datetime import datetime, timedelta

conn = psycopg2.connect(
    host="localhost",
    database="zeropressure",
    user="postgres",
    password="14301910"
)

cur = conn.cursor()
fake = Faker('es_ES')

especialidades = ["Backend", "Frontend", "Seguridad", "DevOps", "QA", "Base de Datos"]
estados = ['Abierto', 'En progreso', 'Resuelto', 'Cerrado']
desarrollos = ['Web', 'Movil']

def generar_id(prefix, num):
    return f"{prefix}{str(num).zfill(6)}"

usuarios = []
ingenieros = []

for i in range(50):
    rut_usuario = generar_id("USR", i+1)
    id_solicitante = generar_id("SOLI", i+1)
    nombre = fake.name()
    email = fake.email()
    cur.execute("INSERT INTO Solicitante (id_solicitante, nombre, email) VALUES (%s,%s,%s)", (id_solicitante, nombre, email))
    cur.execute("INSERT INTO Usuario (id_solicitante, nombre, email, rut_usuario) VALUES (%s,%s,%s,%s)", (id_solicitante, nombre, email, rut_usuario))
    usuarios.append(id_solicitante)

for i in range(50):
    rut_ingeniero = generar_id("ING", i+1)
    id_solicitante = generar_id("SOLI", 50+i+1)
    nombre = fake.name()
    email = fake.email()
    cur.execute("INSERT INTO Solicitante (id_solicitante, nombre, email) VALUES (%s,%s,%s)", (id_solicitante, nombre, email))
    cur.execute("INSERT INTO Ingeniero (id_solicitante, nombre, email, rut_ingeniero) VALUES (%s,%s,%s,%s)", (id_solicitante, nombre, email, rut_ingeniero))
    ingenieros.append(rut_ingeniero)

todos_solicitantes = usuarios + [generar_id("SOLI", 51+i) for i in range(50)]

fecha_inicio = datetime.now() - timedelta(days=10)
contador_solicitudes = {sol: {'funcionalidad': {}, 'error': {}} for sol in todos_solicitantes}
contador_resoluciones = {ing: 0 for ing in ingenieros}

def puede_publicar(solicitante, fecha, tipo):
    dia = fecha.date()
    if dia not in contador_solicitudes[solicitante][tipo]:
        contador_solicitudes[solicitante][tipo][dia] = 0
    return contador_solicitudes[solicitante][tipo][dia] < 25

def registrar_publicacion(solicitante, fecha, tipo):
    dia = fecha.date()
    contador_solicitudes[solicitante][tipo][dia] += 1

for i in range(200):
    id_solicitud = generar_id("FUN", i+1)
    titulo = fake.sentence(nb_words=5)
    estado = random.choice(estados)
    fecha = fake.date_time_between(
        start_date=datetime(2020, 1, 1),
        end_date=datetime(2025, 12, 31)
    )
    autor = random.choice(todos_solicitantes)
    if not puede_publicar(autor, fecha, 'funcionalidad'):
        continue
    registrar_publicacion(autor, fecha, 'funcionalidad')
    cur.execute("INSERT INTO Solicitud (id_solicitud, titulo, estado_solicitud, fecha_publicacion) VALUES (%s,%s,%s,%s)", (id_solicitud, titulo, estado, fecha))
    ambiente = random.choice(desarrollos)
    resumen = fake.text(max_nb_chars=120)
    criterios = [f"- {fake.sentence(nb_words=6)}" for _ in range(3)]
    criterios_aceptacion = "\n".join(criterios)
    cur.execute("INSERT INTO Solicitud_funcionalidad (id_solicitud, titulo, estado_solicitud, fecha_publicacion, ambiente_desarrollo, resumen_solicitud, criterios_aceptacion) VALUES (%s,%s,%s,%s,%s,%s,%s)", (id_solicitud, titulo, estado, fecha, ambiente, resumen, criterios_aceptacion))
    cur.execute("INSERT INTO Creacion_solicitud (id_solicitud, id_solicitante) VALUES (%s,%s)", (id_solicitud, autor))

for i in range(300):
    id_solicitud = generar_id("ERR", i+1)
    titulo = fake.sentence(nb_words=5)
    estado = random.choice(estados)
    fecha = fake.date_time_between(
        start_date=datetime(2020, 1, 1),
        end_date=datetime(2025, 12, 31)
    )
    autor = random.choice(todos_solicitantes)
    if not puede_publicar(autor, fecha, 'error'):
        continue
    registrar_publicacion(autor, fecha, 'error')
    cur.execute("INSERT INTO Solicitud (id_solicitud, titulo, estado_solicitud, fecha_publicacion) VALUES (%s,%s,%s,%s)", (id_solicitud, titulo, estado, fecha))
    descripcion = fake.text(max_nb_chars=180)
    cur.execute("INSERT INTO Solicitud_error (id_solicitud, titulo, estado_solicitud, fecha_publicacion, descripcion) VALUES (%s,%s,%s,%s,%s)", (id_solicitud, titulo, estado, fecha, descripcion))
    cur.execute("INSERT INTO Creacion_solicitud (id_solicitud, id_solicitante) VALUES (%s,%s)", (id_solicitud, autor))

cur.execute("SELECT id_solicitud FROM Solicitud")
solicitudes_todas = [row[0].strip() for row in cur.fetchall()]

for solicitud in solicitudes_todas:
    disponibles = [ing for ing in ingenieros if contador_resoluciones[ing] < 20]
    if not disponibles:
        break
    asignados = random.sample(disponibles, min(3, len(disponibles)))
    for ing in asignados:
        cur.execute("INSERT INTO Resolucion (id_solicitud, rut_ingeniero) VALUES (%s,%s)", (solicitud, ing))
        contador_resoluciones[ing] += 1

cur.execute("SELECT id_solicitud FROM Solicitud")
solicitudes = [row[0].strip() for row in cur.fetchall()]

cur.execute("SELECT rut_ingeniero FROM Ingeniero")
ingenieros = [row[0].strip() for row in cur.fetchall()]

for ing in ingenieros:
    id_solicitud = random.choice(solicitudes)
    especialidad = random.choice(especialidades)
    cur.execute(
        "INSERT INTO Topico (id_solicitud, rut_ingeniero, especialidad) VALUES (%s,%s,%s)",
        (id_solicitud, ing, especialidad)
    )

conn.commit()
cur.close()
conn.close()
print("Base de datos poblada con éxito.")
