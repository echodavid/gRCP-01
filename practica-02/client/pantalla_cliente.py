import grpc
import os
import sys
import time

# Añadir el directorio actual al path para importar los archivos generados
sys.path.append(os.path.dirname(__file__))
import turnos_pb2
import turnos_pb2_grpc

def monitor_pantalla():
    canal = grpc.insecure_channel('localhost:50053')
    stub = turnos_pb2_grpc.TurnoServiceStub(canal)

    print("📺 Conectando a la pantalla de turnos...")
    
    try:
        # Server Streaming para recibir actualizaciones constantes
        for estado in stub.VerPantalla(turnos_pb2.Vacio()):
            # Limpiar pantalla para efecto de monitor en tiempo real
            os.system('clear' if os.name == 'posix' else 'cls')
            
            print("="*50)
            print("         PANTALLA PÚBLICA - CONSULTORIO")
            print("="*50)
            
            print("\n📢 LLAMADOS RECIENTEMENTE:")
            print("-" * 30)
            if not estado.ultimos_llamados:
                print("   Esperando el primer turno...")
            else:
                for t in estado.ultimos_llamados:
                    print(f"  ▶️ {t.nombre:15} | {t.categoria:15}")
            
            print("\n" + "-" * 30)
            print("📊 ESTADÍSTICAS DE COLA (PENDIENTES):")
            print(f"   🔴 ALTA:   {estado.pendientes_por_prioridad.get('ALTA', 0)}")
            print(f"   🟡 MEDIA:  {estado.pendientes_por_prioridad.get('MEDIA', 0)}")
            print(f"   🟢 BAJA:   {estado.pendientes_por_prioridad.get('BAJA', 0)}")
            
            print("\n" + "="*50)
            print(f"Última actualización: {time.strftime('%H:%M:%S')}")
            
    except grpc.RpcError as e:
        print(f"\n❌ Error de conexión con el monitor: {e.details()}")
    except KeyboardInterrupt:
        print("\n👋 Pantalla cerrada.")

if __name__ == '__main__':
    monitor_pantalla()
