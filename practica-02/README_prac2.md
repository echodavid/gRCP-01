# Práctica 2: Tipos de Comunicación en gRPC - Sistemas de Biblioteca y Turnos

Este proyecto implementa dos sistemas para demostrar los 4 tipos de comunicación en gRPC (Unary, Server Stream, Client Stream y Bidirectional Stream).

## 📁 Estructura
- `/proto`: Definiciones de servicios (`library.proto` y `turnos.proto`).
- `/server`: Servidores para biblioteca y gestión de turnos.
- `/client`: Clientes para interactuar con ambos sistemas.
- `/data`: Archivos JSON para persistencia de datos.

## 🛠️ Requisitos
```bash
pip install grpcio grpcio-tools
```

## 🚀 Ejecución del Sistema de Biblioteca (Ejemplo)

1. **Servidor**:
   ```bash
   python3 server/library_server.py
   ```
2. **Cliente**:
   ```bash
   python3 client/library_client.py
   ```

## 🏥 Ejecución del Sistema de Turnos (Ejercicios 1, 2 y 3)

Este sistema centraliza la lógica para el consultorio médico, call center y soporte técnico.

1. **Servidor**:
   ```bash
   python3 server/turno_server.py
   ```
2. **Pantalla Pública (Monitor)**:
   Muestra los últimos llamados y estados de cola en tiempo real (Server Stream).
   ```bash
   python3 client/pantalla_cliente.py
   ```
3. **Generador de Turnos**:
   Permite registrar pacientes o tickets con especialidad/idioma y prioridad (Client Stream).
   ```bash
   python3 client/generador_cliente.py
   ```
4. **Escritorio de Atención**:
   Llama a los turnos según la categoría que atienda (Bidi Stream).
   ```bash
   python3 client/escritorio_cliente.py
   ```

## 📝 Ejercicios Resueltos
- **Médico (Ex 1)**: Filtro por especialidad (Medicina, Pediatría, Odontología).
- **Call Center (Ex 2)**: Filtro por idioma (Español, Inglés, Francés).
- **Soporte (Ex 3)**: Reordenamiento automático de la cola por prioridad (ALTA > MEDIA > BAJA).
