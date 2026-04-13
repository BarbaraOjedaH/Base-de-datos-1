Bárbara Ojeda - 202373012-2
Ninoshka Adriazola - 202203035-6

Detalles iniciales:
- La tarea se realizó en PgAdmin 4, PostgreSQL.
- Para poblar la base de datos se usó un script.py que está generado en Python y este genera lo requerido por la tarea (50 usuarios, 50 ingenieros, 300 solicitudes de gestión de error y 200 solicitudes de nuevas funcionalidades)

Como ejecutar la tarea:
Para asegurar el correcto funcionamiento de la tarea lo primero que se debe de hacer es abrir PgAdmin (ya que se usó PostgreSQL), abrir el archivo "zeropressure.sql" y seleccionar con el cursor todas los apartados que indiquen la creación de alguna tabla, luego abrir el archivo "script.py" y correr el código para poblar la base de datos. Una vez que se hayan ejecutado estos pasos correctamente se pueden realizar las consultas presentes en el archivo "consultas.txt" copiando y pegándolos al final del código generador de la base de datos y seleccionando con el cursor la consulta deseada.
Adicionalmente si se quiere visualizar el modelo y el diccionario de la base de datos consultar el archivo pdf incluido.

IMPORTANTE:
En algunas consultas se verá reflejado que la cantidad de solicitudes es el doble de la pedida, esto por la manera en la que PostgreSQL interpreta las herencias, este detalle será explicado con mayor profundidad en la respectiva defensa.
