"""Banco funcional ESP-AT con comunicación IPv4 real en loopback."""
import csv
import socket
import subprocess
import threading
import time
from pathlib import Path

base = Path(__file__).resolve().parent
salida = base / "evidencia"
salida.mkdir(exist_ok=True)
subprocess.run(["g++", "-std=c++17", str(base/"anfitrion.cpp"), "-o", str(salida/"uno")], check=True)
destino = ("127.0.0.1", 18766)

def ensayo(caso, numero):
    eventos = []
    def registrar(origen, dato):
        eventos.append(f"{origen:12} {dato}")
    recibidos = []
    servidor = socket.socket()
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    if caso != "Sin servicio":
        servidor.bind(destino)
        servidor.listen()
    def atender():
        with servidor.accept()[0] as conexion:
            with conexion.makefile("rb") as flujo:
                recibidos.append(flujo.read(6))
            respuesta = b"BAD:01" if caso == "ACK incorrecto" else b"ACK:01"
            registrar("Servidor TCP", f"RX {recibidos[0]!r} | TX {respuesta!r}")
            conexion.sendall(respuesta)
    hilo = None
    if caso in ("Normal", "ACK incorrecto"):
        hilo = threading.Thread(target=atender, daemon=True)
        hilo.start()
    inicio = time.monotonic()
    with subprocess.Popen([salida/"uno"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE) as uno:
        cliente = None
        def responder(valor):
            registrar("ESP → Uno", valor.strip())
            uno.stdin.write(valor.encode() + b"\r\n")
            uno.stdin.flush()
        for linea in uno.stdout:
            orden = linea.decode().strip()
            registrar("Uno → ESP", orden)
            if orden in ("AT", "ATE0", "AT+CWMODE=1", "AT+CIPMUX=0"):
                responder("OK")
            elif orden == 'AT+CWJAP="AulaIoT","clave-lab"':
                responder("FAIL" if caso == "AP ausente" else "WIFI GOT IP\r\nOK")
            elif orden == 'AT+CIPSTART="TCP","127.0.0.1",18766':
                try:
                    cliente = socket.create_connection(destino, timeout=2)
                    responder("CONNECT\r\nOK")
                except ConnectionRefusedError:
                    responder("ERROR")
            elif orden == "AT+CIPSEND=6" and cliente:
                responder(">")
                cliente.sendall(uno.stdout.read(6))
                ack = cliente.makefile("rb").read(6)
                responder("SEND OK")
                responder("+IPD,6:" + ack.decode())
            elif orden == "AT+CIPCLOSE" and cliente:
                cliente.close()
                responder("OK")
            else:
                responder("ERROR")
        codigo = uno.wait()
        led = int(uno.stderr.read())
    servidor.close()
    if hilo:
        hilo.join(2)
    duracion = round(1000*(time.monotonic()-inicio),1)
    correcto = (led == int(caso=="Normal") and codigo == 1-led and
                recibidos == ([b"UNO:01"] if hilo else []))
    registrar("Resultado", f"D13={led}, {duracion} ms, verifica={correcto}")
    (salida/f"traza-{numero:02}.txt").write_text("\n".join(eventos)+"\n")
    assert correcto, eventos
    return [numero, caso, sum(map(len,recibidos)), led, duracion, "Cumple"]

with (salida/"resultados.csv").open("w",newline="") as archivo:
    tabla = csv.writer(archivo)
    tabla.writerow(["ID","Condición","Bytes en servidor","D13","Duración ms","Veredicto"])
    for numero, caso in enumerate(["Normal"]*5 + ["AP ausente","Sin servicio","ACK incorrecto"],1):
        fila = ensayo(caso, numero)
        tabla.writerow(fila)
        print(*fila,flush=True)
