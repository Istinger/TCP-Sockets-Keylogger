#!/bin/bash

PORT=9999
LOG="monitor_seguridad.log"

echo "=============================="
echo " Monitor de seguridad iniciado"
echo " Puerto vigilado: $PORT"
echo "=============================="

while true; do

    PIDS=$(lsof -t -i:$PORT 2>/dev/null)

    if [ -n "$PIDS" ]; then
        for PID in $PIDS; do
            echo "[ALERTA] Puerto $PORT en uso por PID: $PID"

            PROC_INFO=$(ps -p $PID -o comm= 2>/dev/null)
            echo "[INFO] Proceso: $PROC_INFO"

            echo "$(date) - ALERTA: $PROC_INFO (PID $PID) usando puerto $PORT" >> $LOG

            echo "[ACCION] Terminando proceso..."
            kill $PID

            sleep 1

            if ps -p $PID > /dev/null 2>&1; then
                echo "[FORZADO] kill -9 aplicado"
                kill -9 $PID
            fi

            echo "[OK] Proceso eliminado"
            echo "------------------------------"
        done
    fi

    sleep 10   # ⏳ tiempo entre revisiones

done
