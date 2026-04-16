import grpc
import os
import sys

# Añadir el directorio actual al path para importar los archivos generados
sys.path.append(os.path.dirname(__file__))
import turnos_pb2
import turnos_pb2_grpc

def escritorio_atencion():
    canal = grpc.insecure_channel('localhost:50053')
    stub = turnos_pb2_grpc.TurnoServiceStub(canal)

    print("\n" + "="*30)
    print("   ESCRITORIO DE ATENCIÓN")
    print("="*30)
    esc_id = input("Identificador del escritorio (ej. Consultorio 1, Cubículo A): ")
    
    print("\n¿Qué categoría atiende este escritorio?")
    print(" [1] Medicina General  [2] Pediatría  [3] Odontología")
    print(" [4] Español           [5] Inglés     [6] Francés")
    cat_opt = input("Selección: ")
    cat_map = {
        "1": "Medicina General", "2": "Pediatría", "3": "Odontología",
        "4": "Español", "5": "Inglés", "6": "Francés"
    }
    categoria = cat_map.get(cat_opt, "Otro")

    def flujo_solicitudes():
        while True:
            val = input(f"\n[{esc_id} - {categoria}] Presiona ENTER para llamar al siguiente paciente (o 's' para salir): ")
            if val.lower() == 's':
                break
            yield turnos_pb2.SolicitudAtencion(escritorio_id=esc_id, categoria_atendida=categoria)

    try:
        # Bidirectional Streaming
        respuestas = stub.AtenderTurnos(flujo_solicitudes())
        for ticket in respuestas:
            if ticket.id == 0:
                print(f"⚠️ {ticket.nombre}") # El servidor envía "No hay turnos"
            else:
                print(f"🔔 LLAMANDO: {ticket.nombre} (ID: {ticket.id})")
                print(f"   Prioridad: {ticket.prioridad}")
    except grpc.RpcError as e:
        print(f"❌ Error: {e.details()}")

if __name__ == '__main__':
    escritorio_atencion()
