# Lazy Assistant: AI-Based Focus Monitor
Proyek ini dibuat untuk mengatasi masalah distraksi saat bekerja di depan komputer, khususnya kecanduan cek HP (doomscrolling). Program menggunakan *Computer Vision* untuk memantau keberadaan ponsel di sekitar pengguna dan memberikan peringatan otomatis via Telegram jika durasi pemakaian HP melewati batas.
## 📸 Preview
Berikut adalah tampilan saat program mendeteksi penggunaan handphone dan mengirimkan notifikasi otomatis:

| Deteksi Kamera | Notifikasi Telegram |
|---|---|
| ![Deteksi HP](img/preview.jpeg) | ![Bot Telegram](img/telegram_bot.jpeg) |

## 🛠 Fitur Utama
 * **Real-time Object Detection:** Menggunakan MediaPipe untuk mendeteksi gestur tangan dan posisi HP secara instan.
 * **Smart Timer:** Sistem hanya akan menghitung durasi jika HP terdeteksi terus-menerus (mencegah *false alarm* dari gerakan sekilas).
 * **Telegram Integration:** Notifikasi peringatan dikirim langsung ke perangkat seluler pengguna.
 * **Security First:** Menggunakan .env untuk manajemen API Key agar data sensitif tidak terekspos.
## 🚀 Teknologi yang Digunakan
 * **Python 3.11.7**
 * **OpenCV:** Manajemen *frame* webcam dan pemrosesan gambar.
 * **MediaPipe:** *Machine Learning framework* untuk deteksi landmark tangan.
 * **Requests:** Komunikasi dengan Telegram Bot API.
 * **Python-Decouple:** Manajemen variabel lingkungan (environment variables).
## 📦 Cara Instalasi
 1. **Clone Repositori ini:**
   ```bash
   git clone https://github.com/Hyperionzs/lazy-assistant.git
   cd lazy-assistant
   
   ```
 2. **Buat & Aktifkan Virtual Environment:**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate
   
   ```
 3. **Instal Library yang Dibutuhkan:**
   ```bash
   pip install -r requirements.txt
   
   ```
 4. **Konfigurasi Environment:**
   Buat file .env di folder utama dan masukkan kredensial Telegram Anda:
   ```env
   TELEGRAM_BOT_TOKEN=your_token_here
   TELEGRAM_CHAT_ID=your_id_here
   
   ```
 5. **Jalankan Program:**
   ```bash
   python lazy_assistant.py
   
   ```
## 📋 Cara Kerja
Program akan membuka jendela webcam. Jika tangan Anda terdeteksi berada di area kamera (posisi memegang HP), timer di pojok kiri atas akan mulai berjalan. Jika timer mencapai 10 detik, bot Telegram akan mengirimkan pesan pengingat untuk kembali fokus bekerja. Tekan tombol **'q'** untuk menghentikan program.
## 🚧 Development Notes
 * Saat ini deteksi masih berbasis pada *hand landmarks*. Pengembangan selanjutnya akan difokuskan pada klasifikasi objek yang lebih spesifik untuk membedakan antara memegang HP dan hanya menyentuh wajah.
 * Optimasi penggunaan CPU pada perangkat dengan spesifikasi rendah.