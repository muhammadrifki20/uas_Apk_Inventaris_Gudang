from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ============================================================
# FUNGSI BANTU
# ============================================================
def set_cell_background(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    tcPr.append(shd)

def add_heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    return h

def add_paragraph(doc, text, bold=False, italic=False, align=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    if align:
        p.alignment = align
    return p

def add_bullet(doc, text):
    return doc.add_paragraph(text, style='List Bullet')

def add_number(doc, text):
    return doc.add_paragraph(text, style='List Number')

def add_code_block(doc, code):
    p = doc.add_paragraph()
    run = p.add_run(code)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)
    p.paragraph_format.left_indent = Cm(1)
    return p

# ============================================================
# INISIALISASI DOKUMEN
# ============================================================
doc = Document()

for section in doc.sections:
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(3)
    section.right_margin = Cm(2.5)

style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(12)
style.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')

# ============================================================
# HALAMAN SAMPUL
# ============================================================
for _ in range(3):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("LAPORAN PROYEK AKHIR SEMESTER")
r.bold = True; r.font.size = Pt(18)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("MATA KULIAH STRUKTUR DATA")
r.bold = True; r.font.size = Pt(16)

doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("─" * 50)
r.font.size = Pt(12)

doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Aplikasi Gudang Peralatan Sekolah Berbasis Python\ndengan Algoritma Searching dan Sorting")
r.bold = True; r.font.size = Pt(14)

doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Tema: Inventaris Barang (Tema 3)")
r.font.size = Pt(12)

for _ in range(3):
    doc.add_paragraph()

info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = info.add_run("Disusun oleh:\n\nNIM     : [ISI NIM]\nNama    : [ISI NAMA]\nProgram Studi: Teknik Informatika S-1\nSemester: 3")
r.font.size = Pt(12)

for _ in range(3):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("2026")
r.bold = True; r.font.size = Pt(14)

doc.add_page_break()

# ============================================================
# BAB I PENDAHULUAN
# ============================================================
add_heading(doc, "BAB I\nPENDAHULUAN", level=1)

add_heading(doc, "1.1 Latar Belakang", level=2)
add_paragraph(doc,
    "Pengelolaan peralatan sekolah pada gudang sarana dan prasarana masih sering dilakukan "
    "secara manual menggunakan buku catatan atau spreadsheet sederhana. Metode tersebut rentan "
    "terhadap kesalahan pencatatan, sulit dicari kembali, dan tidak efisien ketika jumlah "
    "peralatan bertambah serta sering terjadi peminjaman oleh siswa maupun guru. Oleh karena itu "
    "diperlukan aplikasi berbasis Python yang mampu mengelola data peralatan sekolah sekaligus "
    "menerapkan algoritma pencarian dan pengurutan untuk meningkatkan efisiensi.")

add_heading(doc, "1.2 Rumusan Masalah", level=2)
for t in [
    "Bagaimana merancang struktur data untuk menyimpan record peralatan sekolah secara terorganisir?",
    "Bagaimana menerapkan Linear Search dan Binary Search pada data peralatan?",
    "Bagaimana menerapkan dua algoritma sorting manual tanpa fungsi bawaan Python?",
    "Bagaimana membangun menu interaktif untuk mengelola data peralatan (CRUD) beserta pencatatan peminjaman dan pengambilan?",
]:
    add_bullet(doc, t)

add_heading(doc, "1.3 Tujuan", level=2)
for t in [
    "Membangun aplikasi gudang peralatan sekolah berbasis Python.",
    "Menerapkan Linear Search dan Binary Search untuk pencarian data.",
    "Menerapkan Bubble Sort dan Insertion Sort secara manual.",
    "Menyediakan menu CRUD yang interaktif dan tervalidasi.",
    "Menyediakan fitur pencatatan stok masuk, pengambilan, peminjaman, dan pengembalian.",
]:
    add_number(doc, t)

# ============================================================
# BAB II ANALISIS DAN PERANCANGAN
# ============================================================
add_heading(doc, "BAB II\nANALISIS DAN PERANCANGAN", level=1)

add_heading(doc, "2.1 Deskripsi Studi Kasus", level=2)
add_paragraph(doc,
    "Aplikasi digunakan untuk mengelola data peralatan pada gudang sekolah. Setiap peralatan "
    "memiliki atribut: kode barang, nama, kategori, harga, dan stok. Pengguna dapat menambah, "
    "menampilkan, mencari, mengurutkan, mengubah, dan menghapus data peralatan melalui menu "
    "berbasis teks, serta mencatat transaksi peminjaman dan pengambilan barang.")

add_heading(doc, "2.2 Kebutuhan Sistem", level=2)
add_paragraph(doc, "Kebutuhan fungsional:", bold=True)
for t in [
    "Tambah data peralatan baru.",
    "Tampilkan seluruh data dalam bentuk tabel.",
    "Cari peralatan menggunakan Linear Search dan Binary Search.",
    "Urutkan data menggunakan Bubble Sort dan Insertion Sort.",
    "Ubah dan hapus data peralatan.",
    "Catat stok masuk, pengambilan, peminjaman, dan pengembalian.",
    "Tampilkan riwayat transaksi.",
    "Keluar program dengan aman.",
]:
    add_bullet(doc, t)

add_paragraph(doc, "Kebutuhan non-fungsional:", bold=True)
for t in [
    "Berjalan pada terminal/console (versi wajib) dan web interaktif (nilai tambah).",
    "Data uji minimal 20 record.",
    "Tidak menggunakan fungsi sort()/sorted() bawaan.",
    "Terdapat validasi input sederhana.",
]:
    add_bullet(doc, t)

add_heading(doc, "2.3 Struktur Data", level=2)
add_paragraph(doc,
    "Data disimpan dalam bentuk List of Dictionary. List digunakan sebagai wadah utama agar data "
    "dapat diiterasi dan diindeks, sedangkan Dictionary menyimpan atribut setiap peralatan dalam "
    "pasangan key-value sehingga mudah diakses berdasarkan nama atribut.")

tabel_sd = doc.add_table(rows=6, cols=3)
tabel_sd.style = 'Table Grid'
header = ["Atribut", "Tipe Data", "Keterangan"]
rows_sd = [
    ["kode", "string", "Kode unik barang (contoh ALT001)"],
    ["nama", "string", "Nama peralatan"],
    ["kategori", "string", "Kategori peralatan"],
    ["harga", "integer", "Harga peralatan (rupiah)"],
    ["stok", "integer", "Jumlah stok tersedia"],
]
for j, h in enumerate(header):
    c = tabel_sd.cell(0, j); c.text = ""
    r = c.paragraphs[0].add_run(h); r.bold = True
    set_cell_background(c, "1F3A5F"); r.font.color.rgb = RGBColor(255,255,255)
for i, row in enumerate(rows_sd, start=1):
    for j, val in enumerate(row):
        tabel_sd.cell(i, j).text = val

add_heading(doc, "2.4 Flowchart (Deskripsi Alur)", level=2)
add_paragraph(doc,
    "Program dimulai → menampilkan menu utama → pengguna memilih menu → "
    "jika pilih 1 (Tambah Data) → input data → validasi → simpan ke list → kembali ke menu. "
    "Jika pilih 3 (Searching) → pilih Linear/Binary → lakukan pencarian → tampilkan hasil. "
    "Jika pilih 4 (Sorting) → pilih atribut → jalankan algoritma → tampilkan data terurut. "
    "Jika pilih 5 (Transaksi) → catat peminjaman/pengambilan → stok berkurang → riwayat tercatat. "
    "Jika pilih 0 (Keluar) → program berhenti.")

add_heading(doc, "2.5 Pseudocode Algoritma Utama", level=2)
pseudo = """FUNCTION linear_search(data, atribut, kunci)
    FOR setiap item IN data DO
        IF item[atribut] == kunci THEN
            RETURN item, indeks
    END FOR
    RETURN None, -1

FUNCTION bubble_sort(data, atribut)
    arr <- salinan data
    FOR i FROM 0 TO n-2 DO
        FOR j FROM 0 TO n-i-2 DO
            IF arr[j][atribut] > arr[j+1][atribut] THEN
                TUKAR arr[j] DAN arr[j+1]
    RETURN arr

FUNCTION binary_search(data, atribut, kunci)
    arr <- bubble_sort(data, atribut)   // wajib terurut dulu
    low <- 0; high <- n - 1
    WHILE low <= high DO
        mid <- (low + high) / 2
        IF arr[mid][atribut] == kunci THEN RETURN arr[mid], mid
        ELSE IF arr[mid][atribut] < kunci THEN low <- mid + 1
        ELSE high <- mid - 1
    RETURN None, -1

FUNCTION insertion_sort(data, atribut)
    arr <- salinan data
    FOR i FROM 1 TO n-1 DO
        key <- arr[i]; j <- i - 1
        WHILE j >= 0 AND arr[j][atribut] > key[atribut] DO
            arr[j+1] <- arr[j]; j <- j - 1
        arr[j+1] <- key
    RETURN arr"""
add_code_block(doc, pseudo)

# ============================================================
# BAB III IMPLEMENTASI
# ============================================================
add_heading(doc, "BAB III\nIMPLEMENTASI", level=1)

add_heading(doc, "3.1 Struktur Program", level=2)
add_paragraph(doc,
    "Program terdiri dari beberapa fungsi utama: tambah_data(), tampilkan_data(), "
    "linear_search(), binary_search(), bubble_sort(), insertion_sort(), ubah_data(), "
    "hapus_data(), catat_stok_masuk(), catat_pengambilan(), catat_peminjaman(), "
    "catat_pengembalian(), serta menu_utama() sebagai pengendali alur.")

add_heading(doc, "3.2 Implementasi Searching", level=2)
add_paragraph(doc,
    "Linear Search memeriksa elemen satu per satu dari awal hingga akhir dengan kompleksitas "
    "O(n). Binary Search bekerja dengan membagi dua ruang pencarian menggunakan indeks low, "
    "high, dan mid sehingga kompleksitasnya O(log n). Sebelum Binary Search dijalankan, "
    "data harus diurutkan terlebih dahulu menggunakan Bubble Sort.")

add_code_block(doc,
"""def binary_search(data, atribut, kunci):
    arr = bubble_sort(data, atribut)  # WAJIB urut dulu
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid][atribut] == kunci:
            return arr[mid], mid
        elif arr[mid][atribut] < kunci:
            low = mid + 1
        else:
            high = mid - 1
    return None, -1""")

add_heading(doc, "3.3 Implementasi Sorting", level=2)
add_paragraph(doc,
    "Bubble Sort membandingkan dua elemen bersebelahan dan menukarnya jika urutannya salah, "
    "sedangkan Insertion Sort menyisipkan elemen ke posisi yang tepat pada bagian yang sudah "
    "terurut. Kedua algoritma ditulis manual tanpa menggunakan fungsi sort()/sorted() bawaan Python.")

add_heading(doc, "3.4 Menu Aplikasi", level=2)
add_paragraph(doc,
    "Menu utama menampilkan pilihan: Tambah Data, Tampilkan Data, Cari Data, Urutkan Data, "
    "Transaksi, Riwayat, Ubah Data, Hapus Data, dan Keluar. Setiap pilihan memanggil fungsi "
    "yang sesuai dan program selalu kembali ke menu utama.")

add_heading(doc, "3.5 Screenshot Program", level=2)
add_paragraph(doc, "[Sisipkan screenshot hasil menjalankan aplikasi di sini]")
add_paragraph(doc, "Contoh: screenshot menu utama, tabel data, hasil Linear Search, "
                   "hasil Binary Search, hasil Bubble Sort, hasil Insertion Sort, "
                   "catat peminjaman, dan riwayat transaksi.")

add_heading(doc, "3.6 Fitur Tambahan (Nilai Plus)", level=2)
for t in [
    "Pencatatan stok masuk (restock peralatan).",
    "Pencatatan pengambilan peralatan oleh siswa/guru/petugas.",
    "Pencatatan peminjaman dengan nama peminjam, barang, jumlah, dan keterangan.",
    "Pencatatan pengembalian barang pinjaman.",
    "Riwayat seluruh transaksi gudang.",
    "Antarmuka web interaktif dengan Streamlit (opsional nilai tambah).",
]:
    add_bullet(doc, t)

# ============================================================
# BAB IV PENGUJIAN DAN PEMBAHASAN
# ============================================================
add_heading(doc, "BAB IV\nPENGUJIAN DAN PEMBAHASAN", level=1)

add_heading(doc, "4.1 Skenario Pengujian", level=2)
uji = [
    ("No", "Fitur yang Diuji", "Input", "Hasil yang Diharapkan", "Status"),
    ("1", "Tambah Data", "ALT023, Proyektor Mini, 3000000, 5", "Data bertambah", "Berhasil"),
    ("2", "Tampilkan Data", "-", "22+ record tampil", "Berhasil"),
    ("3", "Linear Search", "ALT005", "Ditemukan Papan Tulis", "Berhasil"),
    ("4", "Binary Search", "ALT015", "Ditemukan Bola Sepak", "Berhasil"),
    ("5", "Binary Search (tidak ada)", "ALT999", "Pesan tidak ditemukan", "Berhasil"),
    ("6", "Bubble Sort (nama)", "-", "Data terurut A-Z", "Berhasil"),
    ("7", "Insertion Sort (harga)", "-", "Data terurut termurah", "Berhasil"),
    ("8", "Ubah Data", "ALT001", "Harga berubah", "Berhasil"),
    ("9", "Hapus Data", "ALT022", "Data berkurang", "Berhasil"),
    ("10", "Peminjaman", "ALT011, Andi, 2", "Stok berkurang, riwayat bertambah", "Berhasil"),
    ("11", "Pengembalian", "ALT011, Andi, 2", "Stok bertambah, riwayat bertambah", "Berhasil"),
    ("12", "Keluar", "0", "Program berhenti", "Berhasil"),
]
t = doc.add_table(rows=len(uji), cols=5)
t.style = 'Table Grid'
for i, row in enumerate(uji):
    for j, val in enumerate(row):
        c = t.cell(i, j); c.text = ""
        rr = c.paragraphs[0].add_run(val)
        if i == 0:
            rr.bold = True; set_cell_background(c, "1F3A5F"); rr.font.color.rgb = RGBColor(255,255,255)

add_heading(doc, "4.2 Analisis Hasil", level=2)
add_paragraph(doc,
    "Linear Search berhasil menemukan data yang dicari dengan memeriksa setiap elemen. "
    "Binary Search jauh lebih cepat karena membagi ruang pencarian, tetapi wajib mengurutkan "
    "data terlebih dahulu. Bubble Sort dan Insertion Sort keduanya berhasil mengurutkan data "
    "sesuai atribut. Untuk data kecil (22 record) perbedaan kecepatan tidak terasa, namun "
    "secara teoritis Binary Search lebih efisien.")

add_heading(doc, "4.3 Kendala", level=2)
for t in [
    "Binary Search gagal jika data belum terurut, sehingga perlu pemanggilan bubble_sort sebelumnya.",
    "Validasi input angka harus ditangani agar program tidak error saat pengguna memasukkan huruf.",
    "Pada versi Streamlit, widget dengan tipe dan parameter sama perlu key unik untuk menghindari StreamlitDuplicateElementId.",
]:
    add_bullet(doc, t)

# ============================================================
# BAB V KESIMPULAN DAN SARAN
# ============================================================
add_heading(doc, "BAB V\nKESIMPULAN DAN SARAN", level=1)

add_heading(doc, "5.1 Kesimpulan", level=2)
for t in [
    "Aplikasi gudang peralatan sekolah berbasis Python berhasil dibangun.",
    "Linear Search dan Binary Search berhasil diterapkan dan diuji.",
    "Bubble Sort dan Insertion Sort berhasil diimplementasikan manual tanpa fungsi bawaan.",
    "Menu CRUD dan fitur transaksi peminjaman berjalan dengan baik dan tervalidasi.",
    "Versi web interaktif dengan Streamlit memberikan nilai tambah pengalaman pengguna.",
]:
    add_bullet(doc, t)

add_heading(doc, "5.2 Saran", level=2)
for t in [
    "Menambahkan penyimpanan permanen ke file CSV/JSON agar data tidak hilang saat program ditutup.",
    "Menambahkan fitur ekspor laporan ke PDF atau Excel.",
    "Mengembangkan ke GUI desktop (Tkinter) untuk pengalaman pengguna yang lebih baik.",
    "Menambahkan autentikasi pengguna untuk versi web.",
]:
    add_bullet(doc, t)

# ============================================================
# DAFTAR REFERENSI
# ============================================================
add_heading(doc, "DAFTAR REFERENSI", level=1)
for ref in [
    "Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009). Introduction to Algorithms (3rd ed.). MIT Press.",
    "Sedgewick, R., & Wayne, K. (2011). Algorithms (4th ed.). Addison-Wesley.",
    "Python Software Foundation. (2024). Python 3 Documentation. https://docs.python.org/3/",
    "Streamlit. (2024). Streamlit Documentation. https://docs.streamlit.io/",
]:
    add_number(doc, ref)

# ============================================================
# SIMPAN
# ============================================================
output_file = "Laporan_UAS_GudangSekolah.docx"
doc.save(output_file)
print(f"✅ Laporan berhasil dibuat: {output_file}")
print("👉 Buka file di Word, lalu File > Save As > PDF.")
