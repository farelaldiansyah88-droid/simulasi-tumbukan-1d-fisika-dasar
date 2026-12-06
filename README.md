# Simulasi Interaktif Dinamika Tumbukan 1D Berbasis Koefisien Restitusi

Simulasi interaktif tumbukan satu dimensi (1D) berbasis Python untuk memvisualisasikan Hukum Kekekalan Momentum Linier dan perubahan energi kinetik pada berbagai jenis tumbukan. 

Proyek ini dibuat untuk memenuhi tugas mata kuliah Fisika (Tema: **Momentum**) oleh **Kelompok 3**.

## Anggota Kelompok 3
* Farel Aldiansyah
* Muhammad Rifat Naufal
* Andara Nurul Fatimah
* Huriyyah Adzka Hazimah
* Rahma Hanafi

## Fitur Utama
* **Input Parameter Bebas:** Pengguna dapat menentukan massa ($m_1, m_2$), kecepatan awal ($v_1, v_2$), serta koefisien restitusi ($e$) dari rentang $0$ hingga $1$.
* **Klasifikasi Otomatis:** Program otomatis mendeteksi jenis tumbukan (lenting sempurna, lenting sebagian, atau tidak lenting sama sekali) berdasarkan nilai $e$.
* **Laporan Perhitungan Terminal:** Menampilkan tabel perbandingan kecepatan akhir, momentum awal/akhir, impuls ($\Delta p$), serta persentase energi kinetik yang hilang.
* **Simulasi Visual 2D:** Animasi gerak benda pada lintasan tanpa gesekan lengkap dengan panah vektor kecepatan, pantulan dinding elastis, dan efek visual saat terjadi kontak tumbukan.

## Cara Instalasi & Menjalankan Program

1. **Clone repositori ini atau unduh file proyek:**
   ```bash
   git clone https://github.com/farelaldiansyah88-droid/pymomentum-1d.git
   cd pymomentum-1d
   ```

2. **Install library yang dibutuhkan:**
   Pastikan Python sudah terpasang di perangkat Anda, lalu jalankan perintah berikut di terminal:
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan simulasi:**
   ```bash
   python simulasi-tumbukan-1d.py
   ```
   *(Catatan: Sesuaikan nama file `.py` jika Anda mengubahnya).*

## Cara Penggunaan
Setelah program dijalankan, masukkan angka parameter yang diminta pada terminal (gunakan titik `.` atau koma `,` untuk bilangan desimal):
1. Masukkan massa Benda A dan Benda B dalam satuan $\text{kg}$ (harus lebih besar dari $0$).
2. Masukkan kecepatan awal masing-masing benda dalam $\text{m/s}$ (gunakan tanda negatif `-` jika benda bergerak ke arah kiri).
3. Masukkan nilai koefisien restitusi $e$ ($0 \le e \le 1$).
4. Tekan **Enter** untuk melihat hasil perhitungan di terminal sekaligus memunculkan jendela animasi simulasi.

## Konsep Fisika yang Digunakan
Perhitungan kecepatan akhir setelah tumbukan menggunakan persamaan momentum linier dan koefisien restitusi:

$$v_1' = \frac{m_1 v_1 + m_2 v_2 - m_2 e (v_1 - v_2)}{m_1 + m_2}$$

$$v_2' = \frac{m_1 v_1 + m_2 v_2 + m_1 e (v_1 - v_2)}{m_1 + m_2}$$
