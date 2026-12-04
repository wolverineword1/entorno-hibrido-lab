#!/bin/bash
while true; do
    clear
    echo "=========================================================="
    echo "   PANEL MAESTRO - LABORATORIO HIBRIDO EN LA NUBE"
    echo "=========================================================="
    echo " 1. Encender TODO el laboratorio (13 servicios en red)"
    echo " 2. Ver enlace web publico para estudiantes (Cloudflare)"
    echo " 3. Ver consumo de RAM y CPU en tiempo real"
    echo " 4. Entrar al Router Virtual (Consola estilo Cisco)"
    echo " 5. Entrar al Equipo Auditor / Atacante (Subred 1)"
    echo " 6. Probar Balanceador de Carga Nginx (Subred 2)"
    echo " 7. Apagar laboratorio y liberar recursos"
    echo " 0. Salir"
    echo "=========================================================="
    read -p "Elige una opcion [0-7]: " op
    case $op in
        1)
            docker-compose up -d
            docker exec lab_host_lan1 sh -c "apk add --no-cache iproute2 curl nmap tcpdump iptables > /dev/null && ip route replace 172.29.0.0/16 via 172.28.0.1"
            docker exec lab_host_lan2 sh -c "apk add --no-cache iproute2 curl tcpdump iptables > /dev/null && ip route replace 172.28.0.0/16 via 172.29.0.1"
            echo "[OK] Laboratorio encendido y enrutado."
            read -p "Presiona Enter..." ;;
        2)
            docker logs lab_tunel_publico 2>&1 | grep -o 'https://[a-zA-Z0-9.-]*\.trycloudflare\.com' | head -n 1
            echo "Clave VS Code: Laboratorio2026!"
            read -p "Presiona Enter..." ;;
        3)
            docker stats --no-stream --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}"
            read -p "Presiona Enter..." ;;
        4) docker exec -it lab_router_frr vtysh ;;
        5) docker exec -it lab_host_lan1 sh ;;
        6)
            docker exec -it lab_host_lan1 sh -c "for i in 1 2 3 4 5 6; do curl -s http://172.29.0.50; done"
            read -p "Presiona Enter..." ;;
        7)
            docker-compose down
            echo "[OK] Laboratorio apagado."
            read -p "Presiona Enter..." ;;
        0) exit 0 ;;
    esac
done
