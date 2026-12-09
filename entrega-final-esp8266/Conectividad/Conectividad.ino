// UNO Rev3: D0 recibe del ESP y D1 transmite mediante divisor de tensión.
const unsigned long espera = 8000;
// Lee la UART hasta reconocer el sufijo esperado, un rechazo o el tiempo límite.
bool recibir(const char *marca) {
  String linea;
  unsigned long inicio = millis();
  while (millis() - inicio < espera) {
    if (!Serial.available()) continue;
    char c = Serial.read();
    if (c == '\r') continue;
    linea += c;
    if (linea.endsWith(marca)) return true;
    if (linea.endsWith("ERROR") || linea.endsWith("FAIL")) return false;
    if (c == '\n' || linea.length() > 160) linea = "";
  }
  return false;
}
bool comando(const char *orden, const char *fin) {
  Serial.println(orden);
  return recibir(fin);
}
void setup() {
  pinMode(LED_BUILTIN, OUTPUT);
  digitalWrite(LED_BUILTIN, LOW);
  Serial.begin(9600);
  if (!comando("AT", "OK") || !comando("ATE0", "OK") ||
      !comando("AT+CWMODE=1", "OK") ||
      !comando("AT+CWJAP=\"AulaIoT\",\"clave-lab\"", "OK") ||
      !comando("AT+CIPMUX=0", "OK") ||
      !comando("AT+CIPSTART=\"TCP\",\"127.0.0.1\",18766", "OK")) return;
  // El servidor de laboratorio espera exactamente seis bytes, sin salto de línea.
  const char datos[] = "UNO:01";
  if (!comando("AT+CIPSEND=6", ">")) return;
  Serial.print(datos);
  // SEND OK confirma el envío. El acuse del servidor determina el estado de D13.
  bool confirmado = recibir("SEND OK") && recibir("+IPD,6:ACK:01");
  comando("AT+CIPCLOSE", "OK");
  digitalWrite(LED_BUILTIN, confirmado ? HIGH : LOW);
}
void loop() {}
