#include <Arduino.h>
const int EOG_PIN = 33;

void setup()
{
    Serial.begin(9600);
    delay(1000);
}

void loop()
{
    int eogValue = analogRead(EOG_PIN);
    Serial.println(eogValue);
    delay(20);
}
