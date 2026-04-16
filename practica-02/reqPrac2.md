# 🧪 Práctica 2: Tipos de Comunicación en gRPC

## 🎯 Objetivos

- Aplicar los cuatro tipos de comunicación que ofrece gRPC: Unary, Server Streaming, Client Streaming y Bidirectional Streaming.
- Comprender los escenarios de uso adecuados para cada tipo de comunicación RPC.
- Ejecutar un sistema distribuido basado en gRPC entre varias computadoras conectadas en una red local.
- Simular una arquitectura cliente-servidor que represente un servicio colaborativo de biblioteca.

## 🌐 Contexto

Una biblioteca pública digital necesita un sistema de gestión que permita consultar libros, registrar nuevos títulos, y gestionar préstamos y devoluciones en tiempo real. Los usuarios (clientes) se conectan desde diferentes puntos de acceso a un servidor central que mantiene una base de datos actualizada. Se requiere implementar este sistema utilizando gRPC para aprovechar sus capacidades de comunicación eficiente y estructurada.

A través de esta práctica, los estudiantes desarrollarán el servidor y los clientes que componen esta arquitectura, utilizando un archivo JSON como base de datos simulada y ejecutando el sistema de manera distribuida en una red local.

## 🧠 Fundamento teórico

### ¿Qué es gRPC?

gRPC (Google Remote Procedure Call) es un framework de comunicación de alto rendimiento basado en el modelo de llamada a procedimiento remoto (RPC), desarrollado por Google. A diferencia de REST, que se basa en recursos y verbos HTTP, gRPC permite invocar directamente métodos en un servidor remoto como si fueran funciones locales. Esta tecnología utiliza HTTP/2 como protocolo de transporte, lo que habilita multiplexado de conexiones, compresión de encabezados y comunicación bidireccional eficiente. Los mensajes se serializan usando Protocol Buffers (protobuf), un formato binario compacto y extensible.

gRPC resulta especialmente útil en sistemas distribuidos que requieren eficiencia, bajo acoplamiento, y comunicación estructurada, como microservicios, IoT, streaming de datos, y sistemas colaborativos en red.

---

### Tipos de comunicación en gRPC

gRPC soporta **cuatro patrones de comunicación**, cada uno diseñado para cubrir diferentes necesidades dentro de una arquitectura distribuida. A continuación se detallan:

#### 1. Unary RPC

> El cliente realiza una única solicitud al servidor, y este devuelve una única respuesta.

- **Uso típico:** consulta de información puntual, validación, autenticación.
- **Ejemplo:** Solicitar los datos de un libro por ID.

**Secuencia:**
Cliente ──▶ Solicitud única ──▶ Servidor Cliente ◀── Respuesta única ◀── Servidor


#### 2. Server Streaming RPC

> El cliente realiza una solicitud única y el servidor responde con múltiples mensajes de forma secuencial.

- **Uso típico:** transmisión progresiva de datos, notificaciones o listados.
- **Ejemplo:** Obtener el listado completo de libros de la biblioteca.

**Secuencia:**
Cliente ──▶ Solicitud ──▶ Servidor Cliente ◀── Respuesta 1 ◀── Servidor Cliente ◀── Respuesta 2 ◀── Servidor ... Cliente ◀── Respuesta n ◀── Servidor


#### 3. Client Streaming RPC

> El cliente envía una secuencia de mensajes al servidor, y este responde con una única respuesta tras recibir todos los datos.

- **Uso típico:** carga masiva de información, recopilación de sensores, envío por lotes.
- **Ejemplo:** Registrar múltiples libros nuevos en la base de datos.

**Secuencia:**
Cliente ──▶ Mensaje 1 ──▶ Servidor Cliente ──▶ Mensaje 2 ──▶ Servidor ... Cliente ──▶ Mensaje n ──▶ Servidor Cliente ◀── Respuesta única ◀── Servidor


#### 4. Bidirectional Streaming RPC

> Cliente y servidor intercambian mensajes de forma continua y asíncrona. Cada lado puede enviar y recibir múltiples mensajes sin esperar al otro.

- **Uso típico:** monitoreo en tiempo real, chats, procesamiento de eventos.
- **Ejemplo:** Gestión de préstamos y devoluciones de libros con confirmación inmediata.

**Secuencia:**
Cliente ⇄⇄⇄⇄⇄⇄ Servidor (mensajes entrantes y salientes en paralelo)


# 📌 Ejercicio de ejemplo: Sistema de gestión de biblioteca distribuido

### 🎯 Enunciado

Una red de bibliotecas públicas requiere un sistema distribuido que permita a los usuarios:

1. Consultar libros existentes.
2. Obtener el listado completo de libros.
3. Registrar nuevos títulos desde terminales externas.
4. Enviar solicitudes de préstamo y devolución en tiempo real.

El sistema debe ejecutarse en una red local, con una computadora actuando como **servidor central** y las demás como **clientes**. 
Se utilizará gRPC como tecnología de comunicación remota.   
La persistencia de datos se simulará con un archivo `libros.json` que actuará como una base de datos local.

---

## 🗂 Estructura del proyecto

```
grpc_biblioteca/
├── proto/
│   └── library.proto
├── server/
│   └── server.py
├── client/
│   └── menu_cliente.py
├── data/
│   └── libros.json
```
    

---

### 📄 Archivo `proto/library.proto`

```proto
syntax = "proto3";

package biblioteca;

service BibliotecaService {
  rpc ConsultarLibro(LibroID) returns (Libro);
  rpc ListarLibros(Vacio) returns (stream Libro);
  rpc RegistrarLibros(stream Libro) returns (ResumenRegistro);
  rpc TransaccionesTiempoReal(stream Transaccion) returns (stream Confirmacion);
}

message LibroID {
  int32 id = 1;
}

message Libro {
  int32 id = 1;
  string titulo = 2;
  string autor = 3;
}

message Vacio {}

message ResumenRegistro {
  int32 total_registrados = 1;
}

message Transaccion {
  string tipo = 1;
  int32 id_libro = 2;
  string usuario = 3;
}

message Confirmacion {
  string mensaje = 1;
}

```
### 📄 Archivo `data/libros.json` 
```json
[
  { "id": 1, "titulo": "Pedro Páramo", "autor": "Juan Rulfo" },
  { "id": 2, "titulo": "Aura", "autor": "Carlos Fuentes" },
  { "id": 3, "titulo": "Los de abajo", "autor": "Mariano Azuela" },
  { "id": 4, "titulo": "El laberinto de la soledad", "autor": "Octavio Paz" },
  { "id": 5, "titulo": "Balún Canán", "autor": "Rosario Castellanos" },
  { "id": 6, "titulo": "La muerte de Artemio Cruz", "autor": "Carlos Fuentes" },
  { "id": 7, "titulo": "Como agua para chocolate", "autor": "Laura Esquivel" },
  { "id": 8, "titulo": "Arráncame la vida", "autor": "Ángeles Mastretta" },
  { "id": 9, "titulo": "Noticias del Imperio", "autor": "Fernando del Paso" },
  { "id": 10, "titulo": "La región más transparente", "autor": "Carlos Fuentes" }
]
```
### 📄 Archivo `server/server.py`
```python
import grpc
from concurrent import futures
import time
import json
import threading
import os

# Importación de las definiciones y stubs generados por protoc
import library_pb2
import library_pb2_grpc

# Ruta al archivo JSON que simula la base de datos
LIBROS_PATH = os.path.join(os.path.dirname(__file__), '../data/libros.json')

# Objeto de bloqueo para garantizar acceso concurrente seguro al archivo
lock = threading.Lock()

# Carga los datos desde el archivo JSON a un diccionario en memoria
def cargar_libros():
    with lock, open(LIBROS_PATH, 'r') as f:
        return {libro['id']: libro for libro in json.load(f)}

# Guarda el diccionario en memoria de regreso al archivo JSON
def guardar_libros(libros_dict):
    with lock, open(LIBROS_PATH, 'w') as f:
        libros = list(libros_dict.values())
        json.dump(libros, f, indent=2)

# Registra en consola una operación realizada, con marca de tiempo
def log_operacion(msg):
    print(f"[LOG] {time.strftime('%Y-%m-%d %H:%M:%S')} - {msg}")

# Implementación del servicio definido en library.proto
class BibliotecaServiceServicer(library_pb2_grpc.BibliotecaServiceServicer):

    # Implementación de RPC Unary: recibe un ID y devuelve los datos del libro
    def ConsultarLibro(self, request, context):
        libros = cargar_libros()
        libro = libros.get(request.id)
        if libro:
            log_operacion(f"Consulta libro ID {request.id}")
            return library_pb2.Libro(id=libro['id'], titulo=libro['titulo'], autor=libro['autor'])
        # Si no se encuentra, se retorna un error con código NOT_FOUND
        context.set_code(grpc.StatusCode.NOT_FOUND)
        context.set_details('Libro no encontrado')
        return library_pb2.Libro()

    # Implementación de RPC Server Streaming: devuelve todos los libros uno por uno
    def ListarLibros(self, request, context):
        libros = cargar_libros()
        for libro in libros.values():
            log_operacion(f"Envía libro ID {libro['id']}")
            yield library_pb2.Libro(id=libro['id'], titulo=libro['titulo'], autor=libro['autor'])

    # Implementación de RPC Client Streaming: recibe varios libros, los guarda y responde un resumen
    def RegistrarLibros(self, request_iterator, context):
        libros = cargar_libros()
        count = 0
        for libro in request_iterator:
            libros[libro.id] = {"id": libro.id, "titulo": libro.titulo, "autor": libro.autor}
            log_operacion(f"Registro libro ID {libro.id}")
            count += 1
        guardar_libros(libros)
        return library_pb2.ResumenRegistro(total_registrados=count)

    # Implementación de RPC Bidirectional Streaming: recibe transacciones y responde confirmaciones
    def TransaccionesTiempoReal(self, request_iterator, context):
        for transaccion in request_iterator:
            tipo = transaccion.tipo
            id_libro = transaccion.id_libro
            usuario = transaccion.usuario
            mensaje = ""
            if tipo == "prestamo":
                mensaje = f"{usuario} ha tomado prestado el libro {id_libro}"
            elif tipo == "devolucion":
                mensaje = f"{usuario} ha devuelto el libro {id_libro}"
            else:
                mensaje = f"Transacción desconocida para el libro {id_libro}"
            log_operacion(mensaje)
            yield library_pb2.Confirmacion(mensaje=mensaje)

# Configuración y arranque del servidor gRPC
def servir():
    # Se utiliza un grupo de hilos para atender múltiples clientes de forma concurrente
    servidor = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    # Registro del servicio implementado en el servidor
    library_pb2_grpc.add_BibliotecaServiceServicer_to_server(BibliotecaServiceServicer(), servidor)

    # El servidor escucha en el puerto 50052 en todas las interfaces disponibles
    servidor.add_insecure_port('[::]:50052')
    print("Servidor Biblioteca gRPC escuchando en puerto 50052...")

    # Inicio del servidor y espera indefinida
    servidor.start()
    servidor.wait_for_termination()

# Punto de entrada de la aplicación
if __name__ == '__main__':
    servir()


```

### 📄 Archivo `client/menu_cliente.py`
```python
import grpc
import library_pb2
import library_pb2_grpc

# Realiza una solicitud Unary RPC para obtener la información de un libro por su ID
def consultar_libro(stub):
    id_libro = int(input("ID del libro a consultar: "))
    try:
        respuesta = stub.ConsultarLibro(library_pb2.LibroID(id=id_libro))
        print(f"Título: {respuesta.titulo}, Autor: {respuesta.autor}")
    except grpc.RpcError as e:
        print("Error:", e.details())

# Realiza una solicitud Server Streaming para obtener una lista de libros del servidor
def listar_libros(stub):
    print("Listado de libros:")
    for libro in stub.ListarLibros(library_pb2.Vacio()):
        print(f"{libro.id} - {libro.titulo} ({libro.autor})")

# Envía múltiples libros al servidor mediante Client Streaming
def registrar_libros(stub):
    def generar_libros():
        while True:
            id_ = input("ID del libro (enter para terminar): ")
            if not id_:
                break
            titulo = input("Título: ")
            autor = input("Autor: ")
            yield library_pb2.Libro(id=int(id_), titulo=titulo, autor=autor)

    respuesta = stub.RegistrarLibros(generar_libros())
    print(f"Total registrados: {respuesta.total_registrados}")

# Envía y recibe mensajes simultáneamente mediante Bidirectional Streaming
def transacciones_tiempo_real(stub):
    def enviar_transacciones():
        while True:
            tipo = input("Tipo de transacción (prestamo/devolucion, enter para terminar): ")
            if not tipo:
                break
            id_libro = int(input("ID del libro: "))
            usuario = input("Usuario: ")
            yield library_pb2.Transaccion(tipo=tipo, id_libro=id_libro, usuario=usuario)

    respuestas = stub.TransaccionesTiempoReal(enviar_transacciones())
    for r in respuestas:
        print("Confirmación:", r.mensaje)

# Función principal con menú interactivo
def main():
    direccion = input("Dirección del servidor (ej. localhost:50052): ")
    canal = grpc.insecure_channel(direccion)
    stub = library_pb2_grpc.BibliotecaServiceStub(canal)

    # Bucle del menú de opciones
    while True:
        print("\n--- Menú Biblioteca ---")
        print("1. Consultar libro")
        print("2. Listar libros")
        print("3. Registrar libros")
        print("4. Transacciones en tiempo real")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")
        if opcion == '1':
            consultar_libro(stub)
        elif opcion == '2':
            listar_libros(stub)
        elif opcion == '3':
            registrar_libros(stub)
        elif opcion == '4':
            transacciones_tiempo_real(stub)
        elif opcion == '5':
            print("Hasta luego.")
            break
        else:
            print("Opción no válida.")

# Punto de entrada del cliente
if __name__ == '__main__':
    main()


```

## 🧰 Requisitos

- Python 3.10 o superior
- gRPC y herramientas de Protobuf:

```bash
pip install grpcio grpcio-tools
```

## ⚙️ Generación de archivos desde el .proto

Ejecutar desde la raíz del proyecto:

```bash
python3 -m grpc_tools.protoc -Iproto --python_out=server --grpc_python_out=server proto/library.proto

```

Esto generará los archivos `library_pb2.py` y `library_pb2_grpc.py`,  en la carpeta `server/`.


Ejecutar desde la raíz del proyecto:

```bash
 python3 -m grpc_tools.protoc -Iproto --python_out=client --grpc_python_out=client proto/library.proto

```

Esto generará los archivos `library_pb2.py` y `library_pb2_grpc.py`,  en la carpeta `client/`.

## 🚀 Ejecución

### 1. Ejecutar el servidor

```bash
cd server
python server.py
```

### 2. Ejecutar el cliente

```bash
cd client
python menu_cliente.py
```

Ingresa la IP y puerto del servidor, por ejemplo:

```
localhost:50052
```

## 🔁 Tipos de comunicación implementados

- **Unary RPC**: Consultar un libro por ID
- **Server Streaming RPC**: Listar todos los libros
- **Client Streaming RPC**: Registrar múltiples libros
- **Bidirectional Streaming RPC**: Préstamos y devoluciones en tiempo real

## 🔐 Concurrencia y persistencia

- El servidor utiliza `threading.Lock` para acceso seguro a `libros.json`.
- Todas las operaciones quedan registradas en la salida del servidor.

--- 

# Ejercicios Propuestos:

Con base en el codigo de ejemplo, desarrolla los siguientes ejercicios propuestos tomando en cuenta las siguientes consideraciones:
* Debe existir un serividor y al menos 3 clientes
* El procesamiento debe ser concurrente
* Debe simular persistencia de datos
* Debe contar con un log de registros en el servidor

## 🔧 Ejercicio 1: Sistema de turnos para un consultorio médico
Situación:
Un consultorio tiene distintas áreas: medicina general, pediatría y odontología. Los pacientes llegan a una ventanilla y reciben un turno según su necesidad. Las consultas deben recibir a los pacientes por orden.

Requisitos:

El generador permite elegir la especialidad.

El servidor debe distribuir los tickets según el área.

Cada “escritorio” es una especialidad distinta que atiende su propia fila.

La pantalla pública muestra los últimos 3 pacientes llamados por especialidad.

Pista: Usa Map por especialidad para mantener colas independientes.

## 🔧 Ejercicio 2: Centro de atención telefónica multilingüe
Situación:
Un call center recibe llamadas en español, inglés y francés. El generador asigna un idioma al ticket, y cada escritorio solo atiende un idioma.

Requisitos:

El generador incluye el campo “idioma”.

Los escritorios filtran y atienden solo los tickets de su idioma.

Si no hay tickets del idioma asignado, muestra un aviso.

Pista: Valida el idioma en el servidor antes de entregar el ticket a un escritorio.


## 🔧 Ejercicio 3: Soporte técnico con niveles de prioridad
Situación:
Un sistema de soporte recibe tickets con prioridades: baja, media y alta. Los escritorios deben atender siempre primero los tickets de prioridad más alta disponibles.

Requisitos:

El generador selecciona la prioridad.

El servidor reordena automáticamente la cola para que “alta” tenga prioridad.

La pantalla pública muestra la cantidad de tickets pendientes por prioridad.

Pista: Implementa una cola que clasifique automáticamente los tickets según prioridad (usa Array.sort() o unshift/push estratégicamente).
---

# Autoevaluacion
Responde las siguientes preguntas de acuerdo a lo observado al realizar la practica y los ejercicios complementarios:

1. ¿Qué ventajas ofrece gRPC sobre otras tecnologías como REST o WebSockets?

2. ¿Cuál es la principal diferencia entre una llamada Unary y Server Streaming?

3. ¿Qué situaciones reales justifican el uso de Client Streaming?

4. ¿Cuándo conviene usar Bidirectional Streaming en una aplicación?

5. ¿Cómo influye el uso de HTTP/2 en el rendimiento de gRPC?

6. ¿Qué tipo de RPC resulta más simple de implementar y por qué?

7. ¿Cómo gestionaste la conexión del cliente con el servidor usando una IP local?

8. ¿Qué dificultades técnicas enfrentaste al distribuir los clientes en varias computadoras?

9. ¿Cómo validaste que el servidor estaba respondiendo correctamente a múltiples clientes?

10. ¿Qué aprendizajes obtuviste sobre la concurrencia y el procesamiento simultáneo?

11. ¿Qué implica diseñar un protocolo de comunicación en un archivo .proto?

12. ¿Qué implicaciones tiene usar streams continuos en términos de consumo de recursos?

13. ¿Cómo mantuviste el código organizado para cada tipo de cliente?

14. ¿Qué similitudes y diferencias encontraste entre los distintos tipos de RPC?

15. ¿Cómo se relaciona esta práctica con aplicaciones del mundo real como salud, transporte o energía?

---

## Evidencias de desempeño
Suba un *PDF* con la siguiente informacion:

- Capturas de pantalla del ejercicio de ejemplo
- Capurtas del desarrollo de los ejercicios propuestos
- Respuestas a las preguntas de la autoevaluacion


