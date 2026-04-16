import grpc
import os
import sys

# Añadir el directorio actual al path para importar los archivos generados
sys.path.append(os.path.dirname(__file__))

import library_pb2
import library_pb2_grpc

def consultar_libro(stub):
    id_libro = int(input("ID del libro a consultar: "))
    try:
        respuesta = stub.ConsultarLibro(library_pb2.LibroID(id=id_libro))
        print(f"Título: {respuesta.titulo}, Autor: {respuesta.autor}")
    except grpc.RpcError as e:
        print("Error:", e.details())

def listar_libros(stub):
    print("Listado de libros:")
    for libro in stub.ListarLibros(library_pb2.Vacio()):
        print(f"{libro.id} - {libro.titulo} ({libro.autor})")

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

def main():
    direccion = input("Dirección del servidor (ej. localhost:50052): ") or "localhost:50052"
    canal = grpc.insecure_channel(direccion)
    stub = library_pb2_grpc.BibliotecaServiceStub(canal)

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

if __name__ == '__main__':
    main()
