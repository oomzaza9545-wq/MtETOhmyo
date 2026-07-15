#include <esp_now.h>
#include <WiFi.h>

// โครงสร้างข้อมูลที่เปิดรอรับ (ต้องเหมือนกับตัวส่งเป๊ะๆ)
typedef struct struct_message {
  char text[32];
  int count;
} struct_message;

struct_message incomingData;

// ฟังก์ชันที่จะทำงานอัตโนมัติเมื่อมีข้อมูลเด้งเข้ามา (แก้ไขสำหรับบอร์ดเวอร์ชันใหม่แล้ว)
void OnDataRecv(const esp_now_recv_info_t * recv_info, const uint8_t *incomingDataRaw, int len) {
  // คัดลอกข้อมูลดิบเข้าตัวแปรโครงสร้างข้อมูลของเรา
  memcpy(&incomingData, incomingDataRaw, sizeof(incomingData));
  
  Serial.print("\n=== มีข้อมูลส่งเข้ามาลงบอร์ด ===");
  Serial.printf(" ความยาวข้อมูล: %d bytes\n", len);
  Serial.printf(" ข้อความ: %s\n", incomingData.text);
  Serial.printf(" เลขนับรอบ: %d\n", incomingData.count);
  Serial.println("=============================");
}

void setup() {
  Serial.begin(115200);
  
  // เปิด Wi-Fi เป็นโหมด Station
  WiFi.mode(WIFI_STA);
  delay(500);

  // พ่นเลข MAC Address ออกมาให้เห็น (ก๊อปปี้ไปใส่ในโค้ดตัวส่งได้เลย)
  Serial.print("\n[MAC Address] ของบอร์ดตัวรับเครื่องนี้คือ: ");
  Serial.println(WiFi.macAddress());

  // เริ่มระบบ ESP-NOW
  if (esp_now_init() != ESP_OK) {
    Serial.println("เกิดข้อผิดพลาดในการเริ่มต้น ESP-NOW");
    return;
  }
  
  // ลงทะเบียนฟังก์ชันรอรับข้อมูล
  esp_now_register_recv_cb(OnDataRecv);
  Serial.println("ระบบตัวรับพร้อมแล้ว... เปิดสแตนด์บายรอรับข้อมูลไร้สาย");
}

void loop() {
  // ฝั่งตัวรับปล่อยให้ loop ว่างได้เลยครับ ระบบจะตรวจจับและดึงเข้า OnDataRecv เองอัตโนมัติ
  delay(1000);
}