import grpc
import saludo_pb2
import saludo_pb2_grpc

def run():
    # Establecer el canal
    canal = grpc.insecure_channel('localhost:50051')
    stub = saludo_pb2_grpc.SaludadorStub(canal)
    
    # Metadatos para autenticación (Ejercicio 5)
    token_valido = [('token', '12345')]
    
    print("=== Cliente gRPC - Práctica 1 con Ejercicios ===")
    
    # 1 y 2: SayHello con Idioma y Validación
    print("\n--- [Ejercicios 1 y 2] SayHello ---")
    nombre = input("Ingresa tu nombre: ")
    idioma = input("Ingresa idioma (es, en, fr): ")
    try:
        respuesta = stub.SayHello(
            saludo_pb2.SaludoRequest(nombre=nombre, idioma=idioma),
            metadata=token_valido
        )
        print("Respuesta del servidor:", respuesta.mensaje)
    except grpc.RpcError as e:
        print(f"Error: {e.code()} - {e.details()}")

    # 3: Obtener Hora del Servidor
    print("\n--- [Ejercicio 3] ObtenerHoraServidor ---")
    try:
        respuesta_hora = stub.ObtenerHoraServidor(
            saludo_pb2.Empty(),
            metadata=token_valido
        )
        print("Fecha y hora del servidor:", respuesta_hora.fecha_hora)
    except grpc.RpcError as e:
        print(f"Error: {e.code()} - {e.details()}")

    # 4: Saludar Lista
    print("\n--- [Ejercicio 4] SaludarLista ---")
    nombres_test = ["Ana", "Luis", "Zoe"]
    print(f"Enviando lista: {nombres_test}")
    try:
        respuesta_lista = stub.SaludarLista(
            saludo_pb2.ListaNombresRequest(nombres=nombres_test),
            metadata=token_valido
        )
        print("Respuesta del servidor:", respuesta_lista.mensaje)
    except grpc.RpcError as e:
        print(f"Error: {e.code()} - {e.details()}")

    # 5: Prueba de Autenticación Fallida
    print("\n--- [Ejercicio 5] Prueba de Token Inválido ---")
    try:
        print("Realizando llamada con token: '67890' (incorrecto)")
        stub.SayHello(
            saludo_pb2.SaludoRequest(nombre="Pedro", idioma="es"),
            metadata=[('token', '67890')]
        )
    except grpc.RpcError as e:
        print(f"Resultado esperado (Error): {e.code()}")
        print(f"Mensaje de error: {e.details()}")

if __name__ == '__main__':
    run()
