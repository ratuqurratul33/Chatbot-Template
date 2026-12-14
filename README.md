# Chatbot-Template

> ⚠️ **Catatan Penting — Hanya Kerangka (Template) Awal:**  
> Repository ini **hanya berisi kerangka dasar / *starter template* dan catatan eksperimen**, **bukan** aplikasi chatbot siap pakai (*production-ready*) maupun panduan final yang harus diikuti mentah-mentah. Sesuaikan struktur file, *prompt*, model, dan alur kode dengan kebutuhan proyek masing-masing.

---

## 1. Langkah Pertama: Membuat API Key di Google AI Studio

1. Kunjungi **[Google AI Studio](https://aistudio.google.com/)** dan *login* dengan akun Google Anda.
2. Terima *Terms of Service* apabila diminta.
3. Buka menu **API keys** / **Get API key** pada *dashboard* (bila memakai *project* Google Cloud yang sudah ada, impor dulu lewat **Dashboard → Projects → Import projects**).
4. Klik **Create API key**, pilih *project*, lalu **salin** API key yang dihasilkan.
5. Simpan API key di file `.env` lokal Anda—**jangan** pernah menuliskan key secara *hardcode* di kode atau meng-upload `.env` ke GitHub.

---

## 2. Gambaran Isi Kerangka

Isi repository ini masih berupa draf/kerangka awal (seperti *notebook* percobaan, *script* awal, dan aset contoh) yang perlu dirapikan dan disesuaikan sebelum dipakai lebih lanjut:

- File *notebook* (`.ipynb`) dan *script* Python (`.py`) sebagai titik awal eksperimen *prompting* / alur *chatbot*.
- `requirements.txt` sebagai daftar awal dependensi (perlu disesuaikan dengan versi dan paket yang benar-benar dipakai).
- File aset contoh (seperti gambar sampel) yang hanya bersifat placeholder/uji coba.

---

## 3. Setup Lokal Dasar (Opsional / Sesuai Kebutuhan)

1. *Clone* repository:
   ```bash
   git clone [https://github.com/ratuqurratul33/Chatbot-Template.git](https://github.com/ratuqurratul33/Chatbot-Template.git)
   cd Chatbot-Template

### 1. Aktifkan virtual environment lalu pasang dependensi yang diperlukan:

#### pada terminal 
python -m venv .venv
#Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
### 2. Buat file .env di folder utama (pastikan .env sudah masuk ke .gitignore):
#### Cuplikan kode
GEMINI_API_KEY=masukkan_api_key_anda_di_sini

## 4.Pengingat Penggunaan
Perlakukan template ini sebagai titik awal (boilerplate), bukan standar baku.
Rapikan file eksperimen, hapus file yang tidak terpakai, dan uji alur aplikasi secara menyeluruh sebelum digunakan untuk kebutuhan nyata.
