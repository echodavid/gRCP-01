# Respuestas al Cuestionario - Práctica 1 gRPC

### 1. ¿Qué es gRPC y cuál es su principal objetivo en el desarrollo de aplicaciones distribuidas?
gRPC es un framework de código abierto desarrollado por Google para realizar llamadas a procedimientos remotos (RPC) de alto rendimiento. Su principal objetivo es facilitar la comunicación eficiente y transparente entre servicios (microservicios) que pueden estar escritos en diferentes lenguajes y ejecutándose en distintas máquinas.

### 2. ¿Cuál es la diferencia fundamental entre gRPC y una API REST tradicional?
La principal diferencia radica en el protocolo y formato:
- **gRPC:** Utiliza HTTP/2 para el transporte (binario, bidireccional, persistente) y Protocol Buffers (Protobuf) para la serialización de datos (formato binario compacto). Además, se basa en la definición de contratos estrictos mediante archivos `.proto`.
- **REST:** Generalmente utiliza HTTP/1.1 y formatos de texto como JSON o XML. No impone una estructura de contrato estricta por defecto y es menos eficiente en términos de ancho de banda y velocidad de procesamiento comparado con gRPC.

### 3. ¿Qué propósito cumple el archivo `.proto` en un proyecto gRPC?
El archivo `.proto` actúa como el IDL (Interface Definition Language) o contrato. Define la estructura de los mensajes de datos y las firmas de los métodos del servicio gRPC. A partir de este archivo, se genera automáticamente el código para el cliente y el servidor en múltiples lenguajes.

### 4. ¿Qué es Protocol Buffers (Protobuf) y por qué se utiliza en gRPC?
Protocol Buffers es el mecanismo de Google para serializar datos estructurados de manera neutra al lenguaje y a la plataforma. Se utiliza en gRPC porque es mucho más pequeño y rápido de procesar que formatos de texto como JSON/XML, lo que lo hace ideal para sistemas de alta carga y baja latencia.

### 5. ¿Qué comando se utiliza para compilar un archivo `.proto` en un proyecto Python?
Se utiliza el comando:
```bash
python -m grpc_tools.protoc -I./proto --python_out=python --grpc_python_out=python ./proto/saludo.proto
```
Dependiendo de la instalación, puede requerir `python3` y especificar rutas exactas.

### 6. ¿Qué función cumple el archivo `saludo_pb2_grpc.py` en el proyecto?
Contiene el código generado para la parte de infraestructura de gRPC. Incluye la clase `Stub` (cliente) para realizar las peticiones y la clase `Servicer` (servidor) que define la interfaz que el desarrollador debe implementar para ofrecer el servicio.

### 7. ¿Qué hace el método `SayHello` en la práctica y qué tipo de RPC representa?
En la práctica, el método recibe un nombre y devuelve un saludo personalizado. Representa un tipo de RPC **Unary** (Simple RPC), donde el cliente envía una única petición y el servidor responde con un único mensaje.

### 8. ¿Por qué es importante levantar primero el servidor antes que el cliente?
Porque gRPC requiere que el servidor esté escuchando en un puerto específico para que el cliente pueda establecer una conexión de red (el "Canal gRPC"). Si el servidor no está activo, el cliente recibirá un error de conexión inmediata (como `UNAVAILABLE`).

### 9. ¿Cómo se establece la conexión entre cliente y servidor en gRPC desde Python?
Se establece creando un "Canal gRPC" mediante `grpc.insecure_channel('host:puerto')` (para conexiones sin TLS) o `grpc.secure_channel` (con TLS). Este canal se pasa luego al gestor de llamadas o `Stub`.

### 10. Explica brevemente un posible caso de uso real donde gRPC sea preferible sobre REST.
En una arquitectura de **microservicios interna** de alto tráfico (como en sistemas financieros o de streaming), donde la latencia es crítica y los servicios necesitan comunicarse constantemente entre sí. La eficiencia de Protobuf y las capacidades de streaming de HTTP/2 en gRPC permiten un rendimiento mucho mayor que REST/JSON.
