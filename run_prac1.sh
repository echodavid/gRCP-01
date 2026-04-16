#!/bin/bash

# Script para ejecutar la Práctica 1 (gRPC Hola Mundo)

echo "------------------------------------------"
echo "   RECO - Práctica 1: gRPC Hola Mundo"
echo "------------------------------------------"
echo "1) Ejecutar Servidor"
echo "2) Ejecutar Cliente"
echo "3) Salir"
echo "------------------------------------------"
read -p "Selecciona una opción: " opcion

case $opcion in
    1)
        echo "Iniciando Servidor en el puerto 50051..."
        python3 practica-01/python/servidor.py
        ;;
    2)
        echo "Iniciando Cliente..."
        python3 practica-01/python/cliente.py
        ;;
    3)
        echo "Saliendo..."
        exit 0
        ;;
    *)
        echo "Opción no válida."
        exit 1
        ;;
esac
