# Dezra Agent Skill

Paket kerja orisinal untuk Dezra: video proses global tanpa wajah dan tanpa bicara, 12-15 detik, caption Bahasa Inggris, dua slot 19.30 dan 21.30 WIB.

## Prinsip
- Hak bahan harus jelas sebelum produksi. Bahan tanpa bukti izin, footage sendiri, atau animasi orisinal berhenti di rights gate.
- Setiap ide punya ID dan sidik tema untuk mencegah dobel.
- Riset membaca pola outlier terhadap median akun asal, bukan menyalin video, naskah, atau hook orang lain.
- Judul dan teks cover dinilai sebagai satu pasangan.
- Semua komentar dan balasan hanya draf. Paket ini tidak auto-comment, auto-follow, auto-DM, dan tidak posting tanpa persetujuan manusia.
- Skor alat hanya menyaring kelemahan yang terlihat; bukan ramalan viral, views, atau penghasilan.

## Isi
- `docs/IDE_GILA_DEZRA.md` berisi 312 ide sah yang ditandai bisa sekarang, butuh footage Ade, butuh akun/KYC, atau eksperimen.
- `docs/RIWAYAT_DEZRA.md` mencatat perjalanan dari clipper dari nol sampai repo ini, termasuk yang aktif, digantikan, dan ditolak.
- `docs/ROADMAP.md` berisi urutan kerja dan gerbang keputusannya.
- `skills/` berisi panduan kerja per tahap.
- `tools/` berisi alat Python lokal tanpa dependensi dan tanpa jaringan.
- `examples/` berisi data contoh fiktif.
- `tests/` berisi tes otomatis.

## Menjalankan alat
```bash
python3 tools/outlier.py examples/outliers.csv
python3 tools/hook_lint.py examples/hooks.txt
python3 tools/caption_lint.py examples/caption.txt
python3 tools/beats.py examples/beats.json
python3 tools/audit.py examples/audit.csv
python3 -m unittest discover -s tests -v
```

## Alur harian
1. Cek rights gate dan anti-dobel.
2. Baca pola outlier yang relevan.
3. Buat variasi proses orisinal untuk rencana tujuh hari.
4. Nilai pasangan judul-cover, beat sheet, dan caption.
5. Produksi dan QC.
6. Minta persetujuan sebelum publikasi pada slot 19.30 atau 21.30 WIB.
7. Audit hasil memakai outlier dan sends per reach bila data tersedia.

## Batas
Paket ini tidak mengambil footage kamera, tidak mengunggah ke platform, tidak menjamin monetisasi, dan tidak menggantikan pemeriksaan hak, kebijakan platform, atau keputusan manusia. Data contoh seluruhnya fiktif.
