import grpc
import os
import sys

# Añadir el directorio actual al path para importar los archivos generados
sys.path.append(os.path.dirname(__file__))
import turnos_pb2
import turnos_pb2_grpc

def generar_turnos():
    canal = grpc.insecure_channel('localhost:50053')
    stub = turnos_pb2_grpc.TurnoServiceStub(canal)

    def iterador_tickets():
        while True:
            print("\n" + "="*30)
            print("   GENERADOR DE TURNOS")
            print("="*30)
            nombre = input("Nombre del interesado (o enter para salir): ")
            if not nombre:
                break
            
            print("\nSeleccione Categoría:")
            print(" [1] Medicina General  [2] Pediatría  [3] Odontología")
            print(" [4] Español           [5] Inglés     [6] Francés")
            cat_opt = input("Opción: ")
            
            cat_map = {
                "1": "Medicina General", "2": "Pediatría", "3": "Odontología",
                "4": "Español", "5": "Inglés", "6": "Francés"
            }
            categoria = cat_map.get(cat_opt, "General")

            print("\nSeleccione Prioridad:")
            print(" [1] ALTA  [2] MEDIA  [3] BAJA")
            prio_opt = input("Opción: ")
            prio_map = {"1": "ALTA", "2": "MEDIA", "3": "BAJA"}
            prioridad = prio_map.get(prio_opt, "BAJA")

            yield turnos_pb2.TicketRequest(nombre=nombre, categoria=categoria, prioridad=prioridad)
            print(">> Ticket enviado al servidor.")

    try:
        resumen = stub.GenerarTurnos(iterador_tickets())
        print(f"\n✅ Proceso terminado. Total tickets generados: {resumen.total_generados}")
    except grpc.RpcError as e:
        print(f"❌ Error de conexión: {e.details()}")

if __name__ == '__main__':
    generar_turnos()
