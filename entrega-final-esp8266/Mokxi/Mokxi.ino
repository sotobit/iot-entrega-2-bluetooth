// Adaptado del ejemplo Uno on WiFi with an ESP-01 de Mokxi.
// D6 recibe de TX del ESP. D7 transmite mediante el divisor 1k/2k.
#include <WiFiEsp.h>
#include <SoftwareSerial.h>

SoftwareSerial esp(6, 7); // RX, TX

const char ssid[] = "Mokxi-Lab";
const char pass[] = "breadboard";
const char *hosts[] = {"time.mokxi", "weather.mokxi"};

WiFiEspClient client;


void setup() {
  Serial.begin(115200);
  esp.begin(9600);
  WiFi.init(&esp);
  if (WiFi.status() == WL_NO_SHIELD) {
    Serial.println("No ESP-01 answers: check TX, RX and the baud rate.");
    while (true) {}
  }
  Serial.print("Joining ");
  Serial.println(ssid);
  while (WiFi.begin(ssid, pass) != WL_CONNECTED) {
    delay(1000);
  }
  Serial.print("Red conectada. IP del Uno: ");
  Serial.println(WiFi.localIP());
}

void fetch(const char *host) {
  Serial.print("GET http://");
  Serial.print(host);
  Serial.println("/");
  if (!client.connect(host, 80)) {
    Serial.println("Could not connect");
    return;
  }
  client.print("GET / HTTP/1.1\r\nHost: ");
  client.print(host);
  client.print("\r\nConnection: close\r\n\r\n");
  // Read the answer as it arrives, the headers then the body.
  unsigned long start = millis();
  while (millis() - start < 3000) {
    while (client.available()) {
      Serial.write(client.read());
      start = millis();
    }
    if (!client) break; // the server closed the link after the body
  }
  Serial.println();
  client.stop();
}

void loop() {
  fetch(hosts[0]);
  fetch(hosts[1]);
  Serial.println("Fin de las dos consultas.");
  while (true) { delay(1000); }
}
