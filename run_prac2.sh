#!/bin/bash

# Script para ejecutar la Práctica 2 (gRPC Avanzado)

echo "------------------------------------------"
echo "   RECO - Práctica 2: gRPC Avanzado"
echo "------------------------------------------"
echo "[SISTEMA DE BIBLIOTECA - Ejemplo]"
echo "  1) Iniciar Servidor Biblioteca (P:50052)"
echo "  2) Iniciar Cliente Biblioteca"
echo ""
echo "[SISTEMA DE TURNOS - Ejercicios 1, 2 y 3]"
echo "  3) Iniciar Servidor de Turnos (P:50053)"
echo "  4) Iniciar Pantalla Pública (Monitor)"
echo "  5) Iniciar Generador de Turnos"
echo "  6) Iniciar Escritorio de Atención"
echo ""
echo "  7) Salir"
echo "------------------------------------------"
read -p "Selecciona una opción: " opcion

case $opcion in
    1)
        echo "Lanzando Servidor Biblioteca..."
        python3 practica-02/server/library_server.py
        ;;
    2)
        echo "Lanzando Cliente Biblioteca..."
        python3 practica-02/client/library_client.py
        ;;
    3)
        echo "Lanzando Servidor de Turnos..."
        python3 practica-02/server/turno_server.py
        ;;
    4)
        echo "Lanzando Pantalla Pública..."
        python3 practica-02/client/pantalla_cliente.py
        ;;
    5)
        echo "Lanzando Generador de Turnos..."
        python3 practica-02/client/generador_cliente.py
        ;;
    6)
        echo "Lanzando Escritorio de Atención..."
        python3 practica-02/client/escritorio_cliente.py
        ;;
    7)
        echo "Saliendo..."
        exit 0
        ;;
    *)
        echo "Opción no válida."
        exit 1
        ;;
esac
