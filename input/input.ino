#include <esp_now.h>
#include <WiFi.h>

// 1. MAC Address ของบอร์ดตัวรับ (ใส่เลขของคุณให้แล้วครับ)
uint8_t receiverAddress[] = {0xE0, 0x8C, 0xFE, 0xF9, 0x9C, 0xA0};

// โครงสร้างข้อมูลที่จะส่ง
typedef struct struct_message {
  char text[32];
  int count;
} struct_message;

struct_message myData;
esp_now_peer_info_t peerInfo;

// ฟังก์ชันตรวจสอบสถานะ
void OnDataSent(const wifi_tx_info_t *tx_info, esp_now_send_status_t status) {
  Serial.print("[STATUS] ");
  Serial.println(status == ESP_NOW_SEND_SUCCESS ? "ส่งสำเร็จ 🎉" : "ส่งล้มเหลว ❌");
}

void setup() {
  Serial.begin(115200);
  WiFi.mode(WIFI_STA);

  if (esp_now_init() != ESP_OK) {
    Serial.println("เกิดข้อผิดพลาดในการเริ่มต้น ESP-NOW");
    return;
  }

  esp_now_register_send_cb(OnDataSent);
  
  memcpy(peerInfo.peer_addr, receiverAddress, 6);
  peerInfo.channel = 0;  
  peerInfo.encrypt = false;
  
  if (esp_now_add_peer(&peerInfo) != ESP_OK){
    Serial.println("ไม่สามารถลงทะเบียนบอร์ดตัวรับได้");
    return;
  }
  
  Serial.println("\n✅ ระบบพร้อมแล้ว! พิมพ์ข้อความในช่องด้านบนแล้วกด Enter เพื่อส่งได้เลยครับ");
}

int counter = 1;

void loop() {
  // ตรวจสอบว่ามีการพิมพ์ข้อความเข้ามาใน Serial Monitor หรือไม่
  if (Serial.available() > 0) {
    // อ่านข้อความที่คุณพิมพ์เข้ามา
    String inputMessage = Serial.readStringUntil('\n'); 
    inputMessage.trim(); // ตัดช่องว่างส่วนเกินออก
    
    // ถ้าพิมพ์ข้อความเข้ามา (ไม่ใช่การกด Enter เปล่าๆ)
    if (inputMessage.length() > 0) {
      
      // เอาข้อความที่พิมพ์ไปใส่ในกล่องพัสดุ (จำกัดความยาวไม่เกิน 31 ตัวอักษร)
      strncpy(myData.text, inputMessage.c_str(), sizeof(myData.text) - 1);
      myData.text[sizeof(myData.text) - 1] = '\0'; 
      myData.count = counter;

      Serial.println("--------------------------------");
      Serial.printf("กำลังส่งข้อความ: %s [รอบที่ %d]\n", myData.text, myData.count);

      // ยิงข้อมูลออกไปหาตัวรับ
      esp_now_send(receiverAddress, (uint8_t *) &myData, sizeof(myData));
      
      counter++; // นับรอบเพิ่มขึ้น
    }
  }
}