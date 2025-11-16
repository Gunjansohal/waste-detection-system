#include <Servo.h>

Servo servo;

String command = "";
bool servoActive = false;
unsigned long servoStartTime = 0;

void setup() {
  Serial.begin(9600);     // <<< CHANGED
  servo.attach(9);
  servo.write(0);
}

void loop() {

  while (Serial.available() > 0) {
    char c = Serial.read();

    if (c == '\n') {
      processCommand(command);
      command = "";
    } else {
      command += c;
    }
  }

  if (servoActive && millis() - servoStartTime >= 800) {
    servo.write(0);
    servoActive = false;
  }
}

void processCommand(String cmd) {
  cmd.trim();

  if (cmd == "TRIGGER") {
    activateServo();
  }
}

void activateServo() {
  servo.write(90);
  servoStartTime = millis();
  servoActive = true;
}