#include <SPI.h>
#include <MFRC522.h>

#define SS_PIN 10        // Pin Seletor do Chip
#define RST_PIN 9        // Pin Reset
#define PINOUT 3         // Pin Output pra Trigger (ex. LED)

MFRC522 mfrc522(SS_PIN, RST_PIN);   // Cria instância de MFRC522

void setup()
{
  Serial.println("Iniciou");
  Serial.begin(9600);
  SPI.begin();            // Inicializa SPI bus
  mfrc522.PCD_Init();     // Inicializa MFRC522
  pinMode(PINOUT, OUTPUT); // Seta o PINOUT com Output (pra LED, etc)
}

void loop()
{
  // Procura por novo cartões RFID
  if (!mfrc522.PICC_IsNewCardPresent())
  {
    return;   // Nenhum cartão detectado, sai do loop e tenta de novo
  }

  // Seleciona um dos cartões
  if (!mfrc522.PICC_ReadCardSerial())
  {
    return;   // Falhou em ler o cartão, sai do loop e tenta de novo
  }
  
  // Passa por cada byte do UID
  for (byte i = 0; i < mfrc522.uid.size; i++)
  {
    Serial.print(mfrc522.uid.uidByte[i], HEX);  // Printa todos os bytes do Hexadecimal
  }

  Serial.println();  // Nova linha depois do UID

  // Bloqueia leitura PICC para evitar interferência
  mfrc522.PICC_HaltA();        // Para de ler
}