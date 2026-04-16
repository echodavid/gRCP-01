# 🧪 Práctica 1: Introducción a gRPC y Protocol Buffers

## 🧭 Objetivo de la práctica
Comprender los conceptos fundamentales de gRPC y aprender a crear un servicio cliente-servidor básico usando Protocol Buffers como lenguaje de definición de interfaces (IDL). Esta práctica se enfocará en un ejemplo simple de saludo (`SayHello`), donde un cliente envía un nombre y el servidor responde con un saludo personalizado.

---

## 🧠 Fundamentos teóricos

### 📌 ¿Qué es gRPC?
gRPC es un framework de *llamadas a procedimientos remotos (RPC)* desarrollado por Google. Permite que dos aplicaciones (cliente y servidor) se comuniquen entre sí, incluso si están escritas en diferentes lenguajes de programación. gRPC utiliza HTTP/2 como protocolo de transporte y **Protocol Buffers** (protobuf) como lenguaje de definición de mensajes.

### 📌 ¿Qué son los RPC?
Son una técnica que permite a un programa ejecutar una función en otro programa que está en otro servidor o en otro proceso. Es como si se llamara una función local, pero en realidad se ejecuta remotamente.

### 📌 ¿Por qué usar gRPC?
- Comunicación eficiente y rápida.
- Generación automática de código cliente y servidor.
- Soporte para múltiples lenguajes (Java, Python, Go, etc.).
- Ideal para microservicios y sistemas distribuidos.

### 📌 ¿Qué es Protocol Buffers?
Es un lenguaje neutral y eficiente para serializar estructuras de datos. Define cómo deben estructurarse los datos y genera el código necesario para enviar/recibir esos datos en diferentes lenguajes.

---

## 🔄 Comparación de gRPC con otros mecanismos de comunicación

Existen varios mecanismos para permitir la comunicación entre sistemas distribuidos o aplicaciones cliente-servidor. A continuación se describen brevemente y se comparan con gRPC.

🔹 Sockets TCP y UDP

Los sockets son una forma de establecer comunicación directa entre dos puntos finales en una red.

TCP (Transmission Control Protocol) es un protocolo orientado a la conexión, confiable y secuencial.

UDP (User Datagram Protocol) es un protocolo sin conexión, rápido, pero no garantiza entrega ni orden.

🔹 WebSockets

Permiten una comunicación bidireccional en tiempo real entre un navegador web (cliente) y un servidor, utilizando una única conexión persistente sobre HTTP.

🔹 API REST

REST es un estilo arquitectónico basado en HTTP y recursos. Cada recurso se accede a través de una URL y se manipula mediante métodos estándar como GET, POST, PUT y DELETE. Es ampliamente usado en aplicaciones web y móviles.

🔹 gRPC

gRPC proporciona comunicación eficiente mediante HTTP/2, con soporte para múltiples lenguajes, autenticación, transmisión de datos en streaming y generación automática de código a partir de archivos .proto.

### 📊 Tabla comparativa

| Característica                    | gRPC                       | Sockets TCP             | Sockets UDP             | WebSockets              | API REST               |
|----------------------------------|----------------------------|--------------------------|--------------------------|--------------------------|-------------------------|
| Protocolo de transporte          | HTTP/2                     | TCP                      | UDP                      | HTTP/1.1 o HTTP/2        | HTTP/1.1                |
| Formato de mensaje               | Protobuf (binario)         | Binario/Texto            | Binario/Texto            | Texto/Binario            | JSON o XML              |
| Generación automática de código | ✅ Sí                      | ❌ No                    | ❌ No                    | ❌ No                    | ❌ No                   |
| Soporte para múltiples lenguajes| ✅ Sí                      | ✅ Sí                    | ✅ Sí                    | ✅ Sí                    | ✅ Sí                   |
| Soporte para streaming           | ✅ Bidireccional           | ✅ Limitado              | ✅ Limitado              | ✅ Sí                    | ❌ No                   |
| Eficiencia                       | Alta                       | Alta                     | Muy alta (sin control)   | Media                    | Baja-media              |
| Autenticación integrada          | ✅ Opcional con TLS        | ❌ Manual                | ❌ Manual                | ✅ Opcional (TLS)        | ✅ Opcional (TLS)       |
| Adecuado para microservicios     | ✅ Sí                      | ❌ No                    | ❌ No                    | ❌ Parcialmente          | ✅ Sí                   |
| Facilidad de uso                 | Media                      | Baja                     | Baja                     | Alta                     | Alta                    |


### 🧩 ¿Cuándo usar cada uno?

gRPC: Cuando se necesita comunicación eficiente, en tiempo real, entre servicios escritos en distintos lenguajes, especialmente en arquitecturas de microservicios.

Sockets TCP: Cuando se requiere control total de la transmisión de datos, como en juegos multijugador o sistemas de chat personalizados.

Sockets UDP: Ideal para transmisiones donde la velocidad es más importante que la confiabilidad, como videollamadas o streaming de videojuegos.

WebSockets: Cuando se necesita una conexión persistente entre navegador y servidor, por ejemplo, chats web o aplicaciones de trading.

API REST: Perfecto para aplicaciones web y móviles donde la interoperabilidad y simplicidad son prioritarias.


---

## 🧠 Desarrollo de la practica

### ✅ Herramientas necesarias

- [Python 3.10+](https://www.python.org/downloads/)
- [gRPC y Protobuf compilador (protoc)](https://grpc.io/docs/protoc-installation/)
- Editor: VSCode, IntelliJ o terminal

---

## 📦 Estructura del proyecto

```bash
grpc-holamundo/
├── proto/
│   └── saludo.proto          # Archivo de definición del servicio
├── python/
│   ├── cliente.py            # Cliente gRPC en Python
│   ├── servidor.py           # Servidor gRPC en Python
│   ├── saludo_pb2_grpc.py    # Código generado automáticamente
│   └── saludo_pb2.py
```

---

## 🔧 Desarrollo Paso a paso

### 1️⃣ Crear el archivo `.proto`

**Ruta:** `proto/saludo.proto`

```proto
syntax = "proto3";

package saludo;

// Mensaje enviado por el cliente
message SaludoRequest {
  string nombre = 1;
}

// Mensaje de respuesta del servidor
message SaludoReply {
  string mensaje = 1;
}

// Servicio gRPC
service Saludador {
  rpc SayHello (SaludoRequest) returns (SaludoReply);
}
```

---

### 2️⃣ Compilar el archivo `.proto`

#### Para Python:

Primero instala los paquetes necesarios:

```bash
pip install grpcio grpcio-tools
```

Luego, compila con:

```bash
python -m grpc_tools.protoc -I./proto --python_out=python --grpc_python_out=python ./proto/saludo.proto
```

Esto generará dos archivos en el directorio `python/`:
- `saludo_pb2.py`
- `saludo_pb2_grpc.py`

---

### 3️⃣ Crear el servidor gRPC (Python)

**Archivo:** `python/servidor.py`

```python
from concurrent import futures
import grpc
import saludo_pb2
import saludo_pb2_grpc

class SaludadorServicer(saludo_pb2_grpc.SaludadorServicer):
    def SayHello(self, request, context):
        nombre = request.nombre
        mensaje = f"Hola, {nombre}. ¡Bienvenido a gRPC!"
        return saludo_pb2.SaludoReply(mensaje=mensaje)

def servir():
    servidor = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    saludo_pb2_grpc.add_SaludadorServicer_to_server(SaludadorServicer(), servidor)
    servidor.add_insecure_port('[::]:50051')
    servidor.start()
    print("Servidor gRPC en ejecución en puerto 50051...")
    servidor.wait_for_termination()

if __name__ == '__main__':
    servir()
```

---

### 4️⃣ Crear el cliente gRPC (Python)

**Archivo:** `python/cliente.py`

```python
import grpc
import saludo_pb2
import saludo_pb2_grpc

def run():
    canal = grpc.insecure_channel('localhost:50051')
    stub = saludo_pb2_grpc.SaludadorStub(canal)
    nombre_usuario = input("Ingresa tu nombre: ")
    respuesta = stub.SayHello(saludo_pb2.SaludoRequest(nombre=nombre_usuario))
    print("Respuesta del servidor:", respuesta.mensaje)

if __name__ == '__main__':
    run()
```

---

### ▶️ Ejecutar el servicio

1. Abre una terminal y ejecuta el servidor:
   ```bash
   python python/servidor.py
   ```

2. Abre otra terminal y ejecuta el cliente:
   ```bash
   python python/cliente.py
   ```

---

## 🧲 Ejemplo de salida

```bash
# En el cliente
Ingresa tu nombre: Sofía
Respuesta del servidor: Hola, Sofía. ¡Bienvenido a gRPC!
```

---


## 📝 Ejercicios propuestos

A continuación se presentan cinco ejercicios para reforzar los conceptos aprendidos en esta práctica. Todos los ejercicios deben realizarse **modificando el código del servicio `Saludador`** y sus respectivos clientes, de acuerdo con los lineamientos descritos.

---

#### ✅ Ejercicio 1: Saludo en múltiples idiomas
**Objetivo:** Modificar el servidor para que devuelva el saludo en diferentes idiomas, según el parámetro recibido.

**Requerimientos:**
- El mensaje `SaludoRequest` debe incluir un nuevo campo: `idioma` (por ejemplo: `"es"`, `"en"`, `"fr"`).
- El servidor debe responder con el saludo correspondiente al idioma seleccionado.
  - `"es"`: `"Hola"`
  - `"en"`: `"Hello"`
  - `"fr"`: `"Bonjour"`

**Ejemplo esperado:**
```
Entrada: nombre="Luis", idioma="fr"
Respuesta: Bonjour, Luis.
```

---

#### ✅ Ejercicio 2: Validación del nombre
**Objetivo:** Implementar una verificación básica del nombre recibido.

**Requerimientos:**
- Si el nombre está vacío o tiene menos de 2 caracteres, el servidor debe devolver un mensaje indicando que el nombre no es válido.
- Si es válido, se devuelve el saludo como antes.

**Ejemplo esperado:**
```
Entrada: nombre=""
Respuesta: Nombre no válido.
```

---

#### ⚙️ Ejercicio 3: Agregar un nuevo método `ObtenerHoraServidor`
**Objetivo:** Ampliar el archivo `.proto` y el servidor para incluir un segundo método.

**Requerimientos:**
- Agregar un nuevo método RPC llamado `ObtenerHoraServidor` que no recibe parámetros.
- Este método devuelve la hora y fecha actual del servidor en un nuevo mensaje `HoraServidorReply`.

**Ejemplo de respuesta:**
```
Fecha y hora del servidor: 2025-03-31 11:42:00
```

---

#### ⚙️ Ejercicio 4: Registrar múltiples nombres
**Objetivo:** Crear un método que reciba una lista de nombres y devuelva un saludo para cada uno.

**Requerimientos:**
- Agregar un nuevo método llamado `SaludarLista`.
- El mensaje de entrada debe contener una lista de nombres (`repeated string nombres`).
- El servidor devuelve un único mensaje con todos los saludos concatenados.

**Ejemplo esperado:**
```
Entrada: ["Ana", "Luis", "Zoe"]
Respuesta: Hola, Ana. Hola, Luis. Hola, Zoe.
```

---


#### 🧠 Ejercicio 5: Añadir autenticación básica
**Objetivo:** Simular un mecanismo de autenticación simple usando metadatos en la llamada gRPC.

**Requerimientos:**
- El cliente debe enviar un “token de acceso” como metadato (por ejemplo, `"token: 12345"`).
- El servidor debe interceptar la solicitud y verificar que el token esté presente y sea válido.
- Si el token no es válido, el servidor responde con error `UNAUTHENTICATED`.
- Si el token es correcto, se continúa con el saludo.

**Pistas:**
- En Python, puedes acceder a los metadatos con `context.invocation_metadata()`.
- Utiliza `context.abort(grpc.StatusCode.UNAUTHENTICATED, "Token inválido")` para rechazar solicitudes.

**Ejemplo esperado:**
```
Cliente envía: nombre="Pedro", token="12345"
Servidor responde: Hola, Pedro.

Cliente envía: nombre="Pedro", sin token
Servidor responde: ERROR UNAUTHENTICATED
```
---

## 📋 Cuestionario de autoevaluación 

**Instrucciones:** Responde las siguientes preguntas con base en lo aprendido. Verifica tus respuestas comparándolas con la solución sugerida.

---

* 1. ¿Qué es gRPC y cuál es su principal objetivo en el desarrollo de aplicaciones distribuidas?
* 2. ¿Cuál es la diferencia fundamental entre gRPC y una API REST tradicional?
* 3. ¿Qué propósito cumple el archivo `.proto` en un proyecto gRPC?
* 4. ¿Qué es Protocol Buffers (Protobuf) y por qué se utiliza en gRPC?
* 5. ¿Qué comando se utiliza para compilar un archivo `.proto` en un proyecto Python?
* 6. ¿Qué función cumple el archivo `saludo_pb2_grpc.py` en el proyecto?
* 7. ¿Qué hace el método `SayHello` en la práctica y qué tipo de RPC representa?
* 8. ¿Por qué es importante levantar primero el servidor antes que el cliente?
* 9. ¿Cómo se establece la conexión entre cliente y servidor en gRPC desde Python?
* 10. Explica brevemente un posible caso de uso real donde gRPC sea preferible sobre REST.

---




---

## 📚 Glosario

| Término         | Definición |
|----------------|------------|
| gRPC           | Framework de comunicación remota |
| RPC            | Llamadas a procedimientos remotos |
| Protobuf       | Lenguaje de definición de datos |
| Cliente        | Programa que consume un servicio |
| Servidor       | Programa que ofrece un servicio |
| Canal gRPC     | Conexión abierta entre cliente y servidor |

---

## 📌 Recursos adicionales

- [Documentación oficial de gRPC](https://grpc.io/docs/)
- [Protocol Buffers Basics (Google)](https://developers.google.com/protocol-buffers/docs/overview)

