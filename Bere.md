## **_BERE_**
### 1

**Salabisasi:** be-re

**Kelas kata:** Nomina (Kata Benda)

**Makna:** 
Balok horizontal di bagian atas rumah (balok pengikat atas); balok penghubung yang mengikat struktur atap dan tiang-tiang utama rumah tradisional Gayo.

**Fungsi Utama:** 
Digunakan sebagai istilah teknis arsitektur tradisional untuk merujuk pada sistem balok-balok kayu yang dipasang di puncak struktur dinding/tiang rumah, yang berfungsi menopang rangka atap dan mengikat struktur agar kokoh.

**Klasifikasi dan Contoh Penggunaan (Jenis-jenis *Bere*):**
Masyarakat Gayo memiliki taksonomi arsitektur yang sangat presisi untuk membagi balok-balok ini berdasarkan posisi dan fungsinya:
* ***bere bujur***: Balok pengikat atas yang memanjang (sejajar dengan panjang rumah).
* ***bere lintang***: Balok pengikat atas yang melintang (sejajar dengan lebar rumah).
* ***bere naru***: Balok memanjang di atas tiang-tiang utama, di mana dua balok di bagian tengahnya secara khusus berfungsi menopang rangka atap (kuda-kuda).
* ***bere singkih***: Dua balok memanjang yang posisinya miring menurun, terletak di atas bagian beranda/serambi (*sěrambi*).
* ***bere tilé***: Sinonim atau sebutan lain untuk ***bere singkih***.
* ***bere tōp***: Balok memanjang yang posisinya lurus (vertikal/lurus horizontal), yang berfungsi sebagai tumpuan atau sandaran bagi *bere singkih* yang miring.

**Catatan:**
* **Relasi Lintas Entri (Arsitektur Rumah vs. Teknologi Gilingan)**: Pada entri **[WING](./wing#2)** (gilingan tebu / *wingen*), terdapat komponen yang disebut ***bere ni wingen*** (balok penjepit silinder) dan ***bere lintang*** (balok pengunci). Ini membuktikan bahwa konsep ***bere*** (balok pengikat horizontal) tidak hanya digunakan dalam arsitektur rumah (*umah*), tetapi juga diadopsi secara metaforis atau teknis untuk menamai komponen struktural pada mesin/alat tradisional lainnya.
* **Kompleksitas Arsitektur Tradisional Gayo**: Rincian tentang *bere naru, singkih,* dan *tōp* menunjukkan bahwa ciri khas.

---

### 2

**Salabisasi:** be-re

**Kelas kata:** Nomina (Kata Benda)

**Makna:** 
Bara api, arang yang membara, atau arang yang menyala merah tanpa api terbuka.

**Fungsi Utama:** 
Digunakan (biasanya dalam frasa ***bere n rara***) untuk mendeskripsikan tahap akhir dari pembakaran kayu, di mana kayu telah menjadi arang dan memancarkan panas serta cahaya merah yang intens.

**Contoh Penggunaan:**
* ***kayu těmung jěròh bereé***, kayu *těmung* membara dengan sangat baik (menghasilkan bara yang bagus/awet).

**Catatan:**
* **Homonimi Total dengan BERE 1**: ***Bere*** dalam konteks ini sama sekali tidak ada hubungannya dengan balok kayu (arsitektur). Ini adalah homonim murni di mana kata yang sama merujuk pada fenomena fisika/kombusi (bara api).

* **Konteks Etnobotani dan Energi Tradisional**: Frasa ***kayu těmung jěròh bereé*** memberikan wawasan tentang preferensi material bakar masyarakat Gayo. Kayu ***těmung*** secara spesifik diakui memiliki kualitas pembakaran yang unggul untuk menghasilkan bara (*bere*) yang baik, panas, dan tahan lama. Ini penting untuk kegiatan memasak tradisional atau proses metalurgi/pandai besi sederhana.

---

### 3 

**Salabisasi:** be-re

**Kelas kata:** Mengikuti lema yang dirujuk.

**Makna:** 
Varian ejaan atau bentuk dialektal yang merujuk pada lema ***[behre](./Behre.md)***.

---

### **RINGKASAN KEBUTUHAN DISAMBIGUASI UNTUK NLP/LLM (SANGAT KRUSIAL)**

Kata **BERE** adalah contoh klasik **homonimi total** dalam bahasa Gayo. Kesalahan dalam memproses kata ini akan menghasilkan terjemahan yang absurd. Model bahasa harus menerapkan aturan disambiguasi berbasis konteks yang ketat:

```text
IF kata == "bere" THEN
    IF konteks IN ["umah", "bujur", "lintang", "naru", "singkih", "tōp", "wingen"] THEN
        → Makna: BALOK KAYU / BALOK PENGIKAT (Arsitektur/Teknik).
        → Sentimen: Netral (Objek fisik).
        
    ELSE IF konteks IN ["rara", "kayu", "api", "těmung", "panas", "membakar"] THEN
        → Makna: BARA API / ARANG MEMBARA (Fisika/Kombusi).
        → Sentimen: Netral hingga Positif (jika merujuk pada kualitas bara kayu těmung).
        
    ELSE IF konteks == "behre" THEN
        → Makna: Rujukan silang (Lihat lema terkait).
```

**Peringatan *False Friends*:**
- Jangan pernah menerjemahkan ***bere n rara*** sebagai "balok yang merah". Terjemahan yang benar adalah "bara api".
- Jangan pernah menerjemahkan ***bere naru*** sebagai "bara yang utama". Terjemahan yang benar adalah "balok pengikat atas penopang rangka atap".
- Jangan menerjemahkan ***kayu těmung jěròh bereé*** sebagai "kayu těmung menjadi balok". Terjemahan yang benar adalah "kayu těmung menjadi bara yang bagus".