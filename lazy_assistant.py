import cv2
import mediapipe as mp
import time
import requests
from decouple import config # Untuk keamanan API Key

print(mp)
print(dir(mp))



# --- KONFIGURASI TELEGRAM ---
TOKEN = config('TELEGRAM_BOT_TOKEN')
CHAT_ID = config('TELEGRAM_CHAT_ID')

def send_telegram_alert(message):
    """Fungsi untuk mengirim pesan ke Telegram Bot."""
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        requests.post(url, data=payload)
    except Exception as e:
        print(f"Gagal mengirim pesan: {e}")

# --- INISIALISASI MEDIAPIPE (DETEKSI TANGAN) ---
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1, # Cukup deteksi 1 tangan agar cepat
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)
mp_drawing = mp.solutions.drawing_utils # Untuk gambar garis tangan

# --- INISIALISASI WEBCAM ---
cap = cv2.VideoCapture(0) # '0' adalah webcam internal

# --- VARIABEL LOGIKA TIMER ---
phone_detected_counter = 0 # Detik HP terdeteksi
is_phone_detected = False
last_time = time.time() # Waktu saat ini

print("Lazy Assistant dimula... Tekan 'q' untuk berhenti.")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    # Balik gambar agar seperti cermin
    frame = cv2.flip(frame, 1)
    
    # MediaPipe butuh gambar RGB, sedangkan OpenCV pakai BGR
    img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Proses deteksi tangan
    results = hands.process(img_rgb)

    current_time = time.time()
    
    # Default: Tidak ada HP terdeteksi
    is_phone_detected = False 

    # JIKA TANGAN TERDETEKSI
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # SINI: Logika deteksi HP kamu.
        
            is_phone_detected = True 
            # -------------------------------

            # Gambar garis tangan di monitor
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    # --- LOGIKA TIMER ---
    # Hitung selisih waktu dari loop sebelumnya
    delta_time = current_time - last_time 
    
    if is_phone_detected:
        phone_detected_counter += delta_time
        text_color = (0, 0, 255) # Merah
    else:
        phone_detected_counter = 0 # Reset jika tangan hilang
        text_color = (0, 255, 0) # Hijau

    # Update waktu terakhir
    last_time = current_time

    # --- BATAS AMBANG NOTIFIKASI (MISAL: 10 DETIK) ---
    THRESHOLD_SEC = 10
    
    if phone_detected_counter > THRESHOLD_SEC:
        print("ALERT! HP Terdeteksi!")
        send_telegram_alert("⚠️ <b>HELLO LAZY!</b> ⚠️\nSudah 10 detik kamu main HP. Balik kerja/belajar!")
        phone_detected_counter = 0 # Reset timer setelah kirim pesan

    # Tampilkan informasi di jendela webcam
    timer_text = f"Phone: {int(phone_detected_counter)}s / {THRESHOLD_SEC}s"
    cv2.putText(frame, timer_text, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, text_color, 2)
    cv2.imshow("Lazy Assistant - Monitor", frame)

    # Quit jika tekan tombol 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Bersihkan
cap.release()
cv2.destroyAllWindows()
hands.close()