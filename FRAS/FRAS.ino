int greenLed = 8;
int redLed = 9;
int buzzer = 10;

void setup() {
  // Start listening to the USB port at 9600 baud rate
  Serial.begin(9600);
  
  pinMode(greenLed, OUTPUT);
  pinMode(redLed, OUTPUT);
  pinMode(buzzer, OUTPUT);
}

void loop() {
  // Check if Python sent a message
  if (Serial.available() > 0) {
    char signal = Serial.read();

    // 1 = SUCCESSFUL CHECK-IN
    if (signal == '1') { 
      digitalWrite(greenLed, HIGH);
      tone(buzzer, 1000); // High pitch happy beep
      delay(500);         // Wait half a second
      noTone(buzzer);
      digitalWrite(greenLed, LOW);
    }
    
    // 2 = ALREADY LOGGED IN
    else if (signal == '2') {
      // Blink Green twice quickly
      for(int i=0; i<2; i++){
        digitalWrite(greenLed, HIGH);
        tone(buzzer, 1500); 
        delay(150);
        noTone(buzzer);
        digitalWrite(greenLed, LOW);
        delay(150);
      }
    }
    
    // 0 = UNKNOWN FACE
    else if (signal == '0') { 
      digitalWrite(redLed, HIGH);
      tone(buzzer, 300); // Low pitch error buzz
      delay(1000);       // Wait one second
      noTone(buzzer);
      digitalWrite(redLed, LOW);
    }
    // ... your existing code for '1', '2', and '0' ...
    
    // 3 = REGISTRATION SUCCESS JINGLE
    else if (signal == '3') { 
      digitalWrite(greenLed, HIGH);
      
      // Play a 4-note ascending happy jingle
      tone(buzzer, 523); delay(150); // Note C
      tone(buzzer, 659); delay(150); // Note E
      tone(buzzer, 784); delay(150); // Note G
      tone(buzzer, 1046); delay(400); // High C (held longer)
      
      noTone(buzzer);
      digitalWrite(greenLed, LOW);
    }
    // ... your existing code for 1, 2, 0, and 3 ...
    
    // 4 = WAITING FOR CONFIRMATION (Orange Box)
    else if (signal == '4') { 
      digitalWrite(greenLed, HIGH);
      delay(100); // Quick 0.1 second flash
      digitalWrite(greenLed, LOW);
      // Notice: No buzzer here, so it stays silent while waiting!
    }
    // ... your existing code for 1, 2, 0, 3, and 4 ...
    
    // 5 = ADMIN WIPED RECORDS (Alternate Red/Green + Siren Beep)
    else if (signal == '5') { 
      // Loop twice
      for(int i=0; i<2; i++){
        // State 1: Green ON, Red OFF, High Beep
        digitalWrite(greenLed, HIGH);
        digitalWrite(redLed, LOW);
        tone(buzzer, 1200);
        delay(200);

        // State 2: Green OFF, Red ON, Low Beep
        digitalWrite(greenLed, LOW);
        digitalWrite(redLed, HIGH);
        tone(buzzer, 800);
        delay(200);
      }
      
      // Turn everything off when done
      noTone(buzzer);
      digitalWrite(greenLed, LOW);
      digitalWrite(redLed, LOW);
    }
  }
}

