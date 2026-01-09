#include <Arduino.h>
const int EEG_PIN = 35;

void setup()
{
    Serial.begin(9600);
    delay(1000);
}

void loop()
{
    int eegValue = analogRead(EEG_PIN);
    Serial.println(eegValue);
    delay(20);
}
