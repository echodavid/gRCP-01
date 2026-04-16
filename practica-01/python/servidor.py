from concurrent import futures
import grpc
import datetime
import saludo_pb2
import saludo_pb2_grpc

class SaludadorServicer(saludo_pb2_grpc.SaludadorServicer):
    
    def check_auth(self, context):
        # Ejercicio 5: Autenticación básica
        metadata = dict(context.invocation_metadata())
        token = metadata.get('token')
        if token != '12345':
            context.abort(grpc.StatusCode.UNAUTHENTICATED, "Token inválido o ausente")

    def SayHello(self, request, context):
        self.check_auth(context)
        
        # Ejercicio 2: Validación del nombre
        if len(request.nombre) < 2:
            return saludo_pb2.SaludoReply(mensaje="Nombre no válido.")
        
        # Ejercicio 1: Saludo en múltiples idiomas
        saludos = {
            "es": "Hola",
            "en": "Hello",
            "fr": "Bonjour"
        }
        # Buscamos el saludo correspondiente, si no existe o es vacío usamos "Hola"
        prefijo = saludos.get(request.idioma.lower() if request.idioma else "es", "Hola")
        
        mensaje = f"{prefijo}, {request.nombre}."
        return saludo_pb2.SaludoReply(mensaje=mensaje)

    def ObtenerHoraServidor(self, request, context):
        self.check_auth(context)
        # Ejercicio 3: Agregar un nuevo método ObtenerHoraServidor
        ahora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return saludo_pb2.HoraServidorReply(fecha_hora=ahora)

    def SaludarLista(self, request, context):
        self.check_auth(context)
        # Ejercicio 4: Registrar múltiples nombres
        saludos_lista = []
        for nombre in request.nombres:
            saludos_lista.append(f"Hola, {nombre}.")
        
        mensaje_final = " ".join(saludos_lista)
        return saludo_pb2.SaludarListaReply(mensaje=mensaje_final)

def servir():
    servidor = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    saludo_pb2_grpc.add_SaludadorServicer_to_server(SaludadorServicer(), servidor)
    servidor.add_insecure_port('[::]:50051')
    servidor.start()
    print("Servidor gRPC con ejercicios en ejecución en puerto 50051...")
    servidor.wait_for_termination()

if __name__ == '__main__':
    servir()
