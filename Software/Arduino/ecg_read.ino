/*
  Full Awaaz 2.0
  ECG Signal Acquisition
  Board: ESP32
  Baud Rate: 9600
*/
#include <Arduino.h>
const int ECG_PIN = 34; // ADC pin for ECG

void setup()
{
    Serial.begin(9600);
    delay(1000); // Allow serial to stabilize
}

void loop()
{
    int ecgValue = analogRead(ECG_PIN); // Read ECG signal
    Serial.println(ecgValue);           // Send to PC
    delay(20);                          // ~50 samples/sec
}
