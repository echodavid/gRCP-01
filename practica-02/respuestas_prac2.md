# Autoevaluación - Práctica 2 gRPC

### 1. ¿Qué ventajas ofrece gRPC sobre otras tecnologías como REST o WebSockets?
gRPC utiliza **HTTP/2**, lo que permite multiplexación (varias llamadas en una sola conexión TCP), compresión de cabeceras y streaming bidireccional nativo. Además, usa **Protocol Buffers** (formato binario), que es mucho más ligero y rápido de serializar que el JSON de REST. A diferencia de WebSockets, gRPC ofrece un contrato estricto (.proto) y generación automática de código.

### 2. ¿Cuál es la principal diferencia entre una llamada Unary y Server Streaming?
En una llamada **Unary**, el cliente envía una petición y recibe una única respuesta. En **Server Streaming**, el cliente envía una petición y el servidor responde con un flujo (stream) de múltiples mensajes de forma secuencial hasta cerrar la conexión.

### 3. ¿Qué situaciones reales justifican el uso de Client Streaming?
Es ideal para **carga masiva de datos** (por ejemplo, subir miles de registros de ventas), envío de coordenadas GPS constantes desde un dispositivo móvil a un servidor, o envío de logs en tiempo real hacia un recolector centralizado.

### 4. ¿Cuándo conviene usar Bidirectional Streaming en una aplicación?
Cuando ambos extremos necesitan enviarse información de forma asíncrona y simultánea. Casos clásicos son **chats en tiempo real**, videojuegos multijugador, o herramientas de edición colaborativa.

### 5. ¿Cómo influye el uso de HTTP/2 en el rendimiento de gRPC?
HTTP/2 permite enviar mensajes de forma binaria (más eficiente que texto), mantiene conexiones abiertas (reduce el overhead de handshake) y permite que múltiples peticiones viajen al mismo tiempo sin bloquearse entre sí (multiplexing).

### 6. ¿Qué tipo de RPC resulta más simple de implementar y por qué?
El **Unary RPC**, ya que su flujo es idéntico al de una función local o una petición HTTP tradicional: haces una pregunta y esperas una respuesta única. No requiere manejar iteradores o flujos asíncronos complejos.

### 7. ¿Cómo gestionaste la conexión del cliente con el servidor usando una IP local?
Se utiliza `grpc.insecure_channel('IP_DEL_SERVIDOR:PUERTO')`. Es fundamental que el servidor esté escuchando en `[::]` (todas las interfaces) para que sea accesible desde otras máquinas de la red local.

### 8. ¿Qué dificultades técnicas enfrentaste al distribuir los clientes en varias computadoras?
Las principales dificultades suelen ser la **configuración del Firewall** (que puede bloquear los puertos como el 50052/50053) y asegurar que todos los clientes tengan la misma definición del archivo `.proto` y las librerías generadas.

### 9. ¿Cómo validaste que el servidor estaba respondiendo correctamente a múltiples clientes?
Mediante el uso de **logs en la consola del servidor**, observando cómo se intercalaban las peticiones de diferentes clientes y verificando que el flujo de datos fuera consistente en las pantallas de cada uno.

### 10. ¿Qué aprendizajes obtuviste sobre la concurrencia y el procesamiento simultáneo?
La importancia del uso de **Locks (cerrojos)** para proteger recursos compartidos (como el archivo JSON o diccionarios en memoria) y cómo gRPC maneja automáticamente hilos para atender a varios clientes sin bloquear el servidor.

### 11. ¿Qué implica diseñar un protocolo de comunicación en un archivo .proto?
Implica definir un "contrato" inalterable que describe exactamente qué datos se envían, qué tipos de datos son y qué servicios están disponibles. Esto garantiza que el cliente y el servidor siempre hablen el mismo idioma.

### 12. ¿Qué implicaciones tiene usar streams continuos en términos de consumo de recursos?
Mantienen una conexión TCP abierta permanentemente, lo que consume memoria en el servidor y el cliente. También requiere una gestión cuidadosa de los tiempos de espera (timeouts) y la detección de desconexiones para liberar recursos.

### 13. ¿Cómo mantuviste el código organizado para cada tipo de cliente?
Dividiendo el proyecto en carpetas (`client`, `server`, `proto`, `data`) y creando scripts específicos para cada rol del sistema (Generador, Escritorio de atención, Monitor/Pantalla).

### 14. ¿Qué similitudes y diferencias encontraste entre los distintos tipos de RPC?
Todos comparten la base de Protobuf y transporte HTTP/2. La diferencia principal es la **cardinalidad**: Unary (1:1), Server Stream (1:N), Client Stream (N:1) y Bidirectional (N:M).

### 15. ¿Cómo se relaciona esta práctica con aplicaciones del mundo real como salud, transporte o energía?
Es la base de sistemas críticos:
- **Salud**: Gestión de turnos y monitoreo de constantes vitales en tiempo real (Bidi Stream).
- **Transporte**: Seguimiento de flotas de vehículos (Client Streaming).
- **Energía**: Lectura masiva de medidores inteligentes (Server Streaming).
