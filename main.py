import cv2  # Import library OpenCV

def main():
    # Buka koneksi ke kamera
    # Angka 0 = kamera default (kamera laptop lo)
    # Kalau lo punya webcam eksternal, coba ganti ke 1
    kamera = cv2.VideoCapture(0)

    # Cek apakah kamera berhasil dibuka
    if not kamera.isOpened():
        print("ERROR: Kamera tidak bisa dibuka!")
        print("Coba: tutup app lain yang pakai kamera (Zoom, Teams, dll)")
        return  # Keluar dari fungsi kalau kamera gagal

    # Set resolusi ke 640x480 — cukup jelas, hemat RAM
    kamera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    kamera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    print("Kamera aktif! Tekan 'Q' untuk keluar.")

    # Loop utama — ini yang jalan terus selama kamera nyala
    try:
        while True:

        # Ambil 1 frame dari kamera
        # berhasil = True/False (apakah frame berhasil diambil)
        # frame   = data gambarnya (array angka piksel)
            berhasil, frame = kamera.read()

        # Kalau gagal ambil frame (misal kamera dicabut)
            if not berhasil:
                print("ERROR: Gagal baca frame dari kamera.")
                break  
            # Keluar dari loop

        # Tampilkan frame di jendela bernama "Gesture Cam"
            cv2.imshow("Gesture Cam", frame)

        # Tunggu input keyboard selama 1ms
        # Kalau tombol 'Q' ditekan → keluar loop
        # ord('q') = kode angka dari huruf 'q' (= 113)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("Keluar...")
                break

    # Setelah loop selesai — WAJIB cleanup!
    finally:
        kamera.release()        # Lepas koneksi kamera
        cv2.destroyAllWindows() # Tutup semua jendela OpenCV
        print("Program selesai. Sampai jumpa lagii!")

# Titik masuk program — ini konvensi Python yang bener
if __name__ == "__main__":
    main()