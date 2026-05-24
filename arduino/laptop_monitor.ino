// -------- PIN DEFINITIONS --------
#define LM35_PIN A1
#define LDR_PIN  A0

// -------- THRESHOLDS --------
float TEMP_THRESHOLD = 45.0;   // adjust if needed
int LIGHT_THRESHOLD = 900;     // adjust based on your room

void setup() {
  Serial.begin(9600);
}

void loop() {

  // -------- READ TEMPERATURE --------
  int temp_val = analogRead(LM35_PIN);
  float voltage = temp_val * (5.0 / 1023.0);
  float temperature = voltage * 100.0;

  // -------- READ LIGHT --------
  int light_val = analogRead(LDR_PIN);

  // -------- DETERMINE STATUS --------
  String status = "NORMAL";

  if (temperature > TEMP_THRESHOLD) {
    status = "OVERHEAT";
  }
  else if (light_val < LIGHT_THRESHOLD) {
    status = "LOW_LIGHT";
  }

  // -------- SEND DATA --------
  Serial.print("STATUS:");
  Serial.println(status);

  Serial.print("TEMP:");
  Serial.println(temperature);

  Serial.print("LIGHT:");
  Serial.println(light_val);

  Serial.println("----------------");

  delay(1000);
}
