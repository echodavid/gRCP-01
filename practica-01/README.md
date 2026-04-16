# Proyecto gRPC - Práctica 1 (Hola Mundo con Ejercicios)

Este proyecto es una implementación completa de la Práctica 1 de Sistemas en Red, que introduce los conceptos de gRPC y Protocol Buffers en Python. Incluye la funcionalidad básica de saludo y cinco ejercicios adicionales.

## 📋 Estructura del Proyecto

```text
practica-01/
├── proto/
│   └── saludo.proto          # Definición del servicio y mensajes
├── python/
│   ├── servidor.py           # Servidor gRPC implementado
│   ├── cliente.py            # Cliente gRPC para pruebas
│   ├── saludo_pb2.py         # Código generado (mensajes)
│   └── saludo_pb2_grpc.py    # Código generado (servicios)
├── req.md                    # Requerimientos originales
├── respuestas.md             # Respuestas al cuestionario
└── README.md                 # Este archivo
```

## 🛠️ Requisitos Previos

Tener instalado Python 3.9+ y las librerías necesarias:

```bash
pip install grpcio grpcio-tools
```

## 🚀 Instrucciones de Ejecución

### 1. Compilar el archivo .proto (Opcional)
Si realizas cambios en `proto/saludo.proto`, debes recompilar:

```bash
python3 -m grpc_tools.protoc -Ipractica-01/proto --python_out=practica-01/python --grpc_python_out=practica-01/python practica-01/proto/saludo.proto
```

### 2. Iniciar el Servidor
En una terminal, ejecuta:

```bash
python3 practica-01/python/servidor.py
```
El servidor escuchará solicitudes en el puerto `50051`.

### 3. Ejecutar el Cliente
En **otra terminal**, ejecuta el cliente interactivo:

```bash
python3 practica-01/python/cliente.py
```

## ✨ Funcionalidades Implementadas (Ejercicios)

- **Ejercicio 1: Idiomas**: Permite elegir entre `es`, `en` o `fr` para el saludo.
- **Ejercicio 2: Validación**: El servidor rechaza nombres de menos de 2 caracteres.
- **Ejercicio 3: Hora del Servidor**: Un nuevo método permite consultar la fecha y hora actual del servidor.
- **Ejercicio 4: Saludar Lista**: Permite enviar una lista de nombres y recibir saludos concatenados.
- **Ejercicio 5: Autenticación**: Todas las llamadas requieren que el cliente envíe un token (`12345`) en los metadatos. El cliente incluye una prueba de error con un token inválido.

## 📝 Cuestionario
Las respuestas a las preguntas de autoevaluación se encuentran en el archivo [respuestas.md](respuestas.md).
