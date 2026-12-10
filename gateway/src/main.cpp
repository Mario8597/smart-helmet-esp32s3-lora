#include <Arduino.h>
#include <SPI.h>
#include <LoRa.h>
#include <string.h>

constexpr uint8_t LORA_SCK  = 18;
constexpr uint8_t LORA_MISO = 19;
constexpr uint8_t LORA_MOSI = 23;
constexpr uint8_t LORA_SS   = 5;
constexpr uint8_t LORA_RST  = 14;
constexpr uint8_t LORA_DIO0 = 26;

constexpr long LORA_FRECUENCIA = 433E6;

bool alertaCaidaMostrada = false;

void procesarPaquete(const char *paquete) {
  
  if (strstr(paquete, "TIPO:ESTADO,MSG:") != nullptr) {
  Serial.println("------------------------------");
  Serial.print("ESTADO DEL EMISOR: ");

  const char *mensaje = strstr(paquete, "MSG:");

  if (mensaje != nullptr) {
    Serial.println(mensaje + 4);
  } else {
    Serial.println(paquete);
  }

  return;
  }

  bool hayCaida = strstr(paquete, "FALL:1") != nullptr;

  Serial.println("------------------------------");
  Serial.print("Paquete recibido: ");
  Serial.println(paquete);

  if (hayCaida && !alertaCaidaMostrada) {
    Serial.println("!!! ALERTA: CAIDA CONFIRMADA !!!");
    alertaCaidaMostrada = true;
  }

  if (!hayCaida) {
    alertaCaidaMostrada = false;
  }

  if (strstr(paquete, "CASCO:0") != nullptr) {
    Serial.println("Aviso: casco no detectado.");
  }

  if (strstr(paquete, "CASCO:-1") != nullptr) {
    Serial.println("Aviso: no hay lectura valida del sensor de casco.");
  }

  if (strstr(paquete, "NIVEL:PELIGRO") != nullptr) {
    Serial.println("Aviso MQ-7: lectura experimental/no calibrada.");
  }
}

void setup() {
  Serial.begin(115200);
  delay(1000);

  Serial.println("Iniciando receptor LoRa...");

  SPI.begin(LORA_SCK, LORA_MISO, LORA_MOSI, LORA_SS);

  LoRa.setPins(LORA_SS, LORA_RST, LORA_DIO0);

  if (!LoRa.begin(LORA_FRECUENCIA)) {
    Serial.println("Error: no se pudo iniciar LoRa.");

    while (true) {
      delay(1000);
    }
  }

  LoRa.enableCrc();

  Serial.println("Receptor LoRa listo. Esperando paquetes...");
}

void loop() {
  int tamanoPaquete = LoRa.parsePacket();

  if (tamanoPaquete == 0) {
    return;
  }

  char paquete[256];
  size_t posicion = 0;

  while (LoRa.available() && posicion < sizeof(paquete) - 1) {
    paquete[posicion++] = static_cast<char>(LoRa.read());
  }

  paquete[posicion] = '\0';

  procesarPaquete(paquete);

  Serial.print("RSSI: ");
  Serial.print(LoRa.packetRssi());
  Serial.println(" dBm");

  Serial.print("SNR: ");
  Serial.print(LoRa.packetSnr());
  Serial.println(" dB");
}
