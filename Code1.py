import os
import time
import socket
from pathlib import Path
from subprocess import call

# =============================
# กำหนดค่า Input / Output (ค่าคงที่)
# =============================

USB_MOUNT_PATH = "/media/pi/USB"        # ตำแหน่ง USB drive (input)
MUSIC_PATH = "/home/pi/music"           # ตำแหน่งเก็บไฟล์เพลง (output)
MPD_CONF = "/etc/mpd.conf"              # config ของ MPD server
SPEAKER_OUTPUT = "3.5mm audio jack"     # ช่องเสียงที่ใช้ (output)
HOST = socket.gethostname()
IP = socket.gethostbyname(HOST)

# =============================
# ฟังก์ชันการทำงานหลัก
# =============================

def connect_network():
    print("เชื่อมต่อเครือข่าย...")
    time.sleep(2)
    print(f"IP Address ของ Raspberry Pi: {IP}")

def load_music_from_usb():
    print("โหลดไฟล์เพลงจาก USB...")
    if not os.path.exists(USB_MOUNT_PATH):
        print("ไม่พบ USB drive")
        return
    
    Path(MUSIC_PATH).mkdir(parents=True, exist_ok=True)
    os.system(f"cp {USB_MOUNT_PATH}/*.mp3 {MUSIC_PATH}")
    print("คัดลอกไฟล์เพลงเสร็จแล้ว ->", MUSIC_PATH)

def start_mpd_server():
    print("เริ่มต้น MPD Music Server...")
    call(["systemctl", "start", "mpd"])
    print("MPD Server ทำงานแล้ว (Config:", MPD_CONF, ")")

def play_music():
    print("เริ่มเล่นเพลงผ่าน", SPEAKER_OUTPUT)
    os.system("mpc update")      # อัปเดตเพลงใหม่
    os.system("mpc clear")       # เคลียร์ playlist เก่า
    os.system("mpc add /")       # เพิ่มเพลงทั้งหมด
    os.system("mpc play")        # เล่นเพลง
    print("กำลังเล่นเพลงออกลำโพง...")

# =============================
# Main Program
# =============================

def main():
    print("===== เริ่มต้นระบบ Music Server =====")
    connect_network()
    load_music_from_usb()
    start_mpd_server()
    play_music()
    print("===== ระบบพร้อมใช้งาน =====")

if __name__ == "__main__":
    main() 