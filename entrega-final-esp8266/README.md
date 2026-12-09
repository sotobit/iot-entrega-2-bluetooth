# Conectividad IP con Arduino Uno y ESP8266
El artículo presenta el cableado propuesto y los resultados del banco funcional. El sketch de Conectividad/ se compila en Linux mediante anfitrion.cpp. El modelo ESP-AT de laboratorio.py comunica el sketch con un servidor TCP real por loopback.

## Reproducir
Con Python 3, g++ y el puerto TCP local 18766 disponible, descomprimir el proyecto y ejecutar desde esta carpeta:

    python3 laboratorio.py

La ejecución reemplaza evidencia/resultados.csv y las ocho trazas. Para conservar los originales, ejecutar sobre una copia. Los ensayos 1 a 5 verifican el acuse correcto. Los ensayos 6 a 8 prueban asociación fallida, puerto cerrado y acuse incorrecto. Cada ID del CSV corresponde al número del archivo de traza. D13 vale 1 cuando el sketch reconoce el acuse.

## Archivos
Articulo.pdf contiene el informe. articulo.html es su fuente editable. circuito.dot y circuito.png documentan el cableado. Los dos PNG de evidencia muestran la salida registrada en el banco funcional. La carpeta Conectividad contiene el sketch. El modelo no ejecuta el firmware binario de las placas.

## Circuito en Mokxi
Abrir la dirección de Mokxi/Enlace.txt o importar Mokxi/Circuito.mokxi.json desde File menu → Open JSON or SPICE. Pulsar Run. El proyecto adapta el montaje oficial Uno on WiFi with an ESP-01 y envía dos consultas HTTP mediante WiFiEsp. El sketch de esta variante se conserva en Mokxi/Mokxi.ino. El monitor de la ejecución y su captura están en evidencia/. Las ocho trazas numeradas pertenecen al banco TCP local complementario.
