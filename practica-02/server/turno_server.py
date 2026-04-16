import grpc
from concurrent import futures
import time
import json
import threading
import os
import sys

# Añadir el directorio actual al path para importar los archivos generados
sys.path.append(os.path.dirname(__file__))
import turnos_pb2
import turnos_pb2_grpc

# Persistencia
DATA_DIR = os.path.join(os.path.dirname(__file__), '../data')
TURNOS_PATH = os.path.join(DATA_DIR, 'turnos.json')

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

lock = threading.Lock()

class TurnoServer(turnos_pb2_grpc.TurnoServiceServicer):
    def __init__(self):
        self.cola_pendientes = []
        self.ultimos_llamados = []
        self.proximo_id = 1
        self.cargar_datos()

    def cargar_datos(self):
        if os.path.exists(TURNOS_PATH):
            try:
                with lock, open(TURNOS_PATH, 'r') as f:
                    data = json.load(f)
                    self.cola_pendientes = data.get('pendientes', [])
                    self.ultimos_llamados = data.get('llamados', [])
                    if self.cola_pendientes or self.ultimos_llamados:
                        todos = self.cola_pendientes + self.ultimos_llamados
                        self.proximo_id = max((t['id'] for t in todos), default=0) + 1
            except Exception as e:
                print(f"Error cargando turnos: {e}")

    def guardar_datos(self):
        with lock, open(TURNOS_PATH, 'w') as f:
            json.dump({
                'pendientes': self.cola_pendientes,
                'llamados': self.ultimos_llamados
            }, f, indent=2)

    def log(self, msg):
        print(f"[TURNO-SERVER] {time.strftime('%H:%M:%S')} - {msg}")

    def prioritizar(self):
        # Ejercicio 3: Reordenar por prioridad (ALTA > MEDIA > BAJA)
        prio_val = {"ALTA": 0, "MEDIA": 1, "BAJA": 2}
        self.cola_pendientes.sort(key=lambda x: prio_val.get(x['prioridad'], 3))

    def GenerarTurnos(self, request_iterator, context):
        count = 0
        for req in request_iterator:
            with lock:
                ticket = {
                    "id": self.proximo_id,
                    "nombre": req.nombre,
                    "categoria": req.categoria,
                    "prioridad": req.prioridad
                }
                self.cola_pendientes.append(ticket)
                self.proximo_id += 1
                count += 1
                self.prioritizar()
            self.log(f"TICKET GENERADO: {ticket['nombre']} | Cat: {ticket['categoria']} | Prio: {ticket['prioridad']}")
        self.guardar_datos()
        return turnos_pb2.ResumenTurnos(total_generados=count)

    def AtenderTurnos(self, request_iterator, context):
        # Bidirectional Streaming
        for sol in request_iterator:
            ticket_atendido = None
            with lock:
                # Ejercicios 1 y 2: Filtrar por categoría (Especialidad o Idioma)
                for i, t in enumerate(self.cola_pendientes):
                    if t['categoria'].lower() == sol.categoria_atendida.lower():
                        ticket_atendido = self.cola_pendientes.pop(i)
                        break
                
                if ticket_atendido:
                    self.ultimos_llamados.insert(0, ticket_atendido)
                    self.ultimos_llamados = self.ultimos_llamados[:10]
                    self.log(f"ESCRITORIO {sol.escritorio_id} LLAMANDO A: {ticket_atendido['nombre']} ({ticket_atendido['categoria']})")
                    self.guardar_datos()
                    yield turnos_pb2.Ticket(**ticket_atendido)
                else:
                    self.log(f"CONSULTA: Escritorio {sol.escritorio_id} buscaba '{sol.categoria_atendida}' pero está vacía.")
                    # Respondemos con un ID 0 para indicar que no hay nada
                    yield turnos_pb2.Ticket(id=0, nombre="No hay turnos", categoria=sol.categoria_atendida, prioridad="")

    def VerPantalla(self, request, context):
        # Server Streaming
        while context.is_active():
            with lock:
                # Ejercicio 3: Mostrar cantidad por prioridad
                pendientes = {"ALTA": 0, "MEDIA": 0, "BAJA": 0}
                for t in self.cola_pendientes:
                    p = t['prioridad']
                    if p in pendientes:
                        pendientes[p] += 1
                
                # Ejercicio 1: Mostrar últimos 3 llamados
                ultimos = [turnos_pb2.Ticket(**t) for t in self.ultimos_llamados[:3]]
                
                estado = turnos_pb2.EstadoCola(
                    ultimos_llamados=ultimos,
                    pendientes_por_prioridad=pendientes
                )
            yield estado
            time.sleep(3)

def servir():
    servidor = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    turnos_pb2_grpc.add_TurnoServiceServicer_to_server(TurnoServer(), servidor)
    servidor.add_insecure_port('[::]:50053')
    print("🚀 Servidor de Turnos iniciado en el puerto 50053")
    servidor.start()
    servidor.wait_for_termination()

if __name__ == '__main__':
    servir()
