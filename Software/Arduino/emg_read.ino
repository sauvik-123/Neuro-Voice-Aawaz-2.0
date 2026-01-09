#include <Arduino.h>
const int EMG_PIN = 32;

void setup()
{
    Serial.begin(9600);
    delay(1000);
}

void loop()
{
    int emgValue = analogRead(EMG_PIN);
    Serial.println(emgValue);
    delay(20);
}
