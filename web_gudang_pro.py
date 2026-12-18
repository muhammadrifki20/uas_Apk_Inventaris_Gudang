import streamlit as st
import os
from datetime import datetime
from gtts import gTTS

# ============================================================
# KONFIGURASI HALAMAN
# ============================================================
st.set_page_config(
    page_title="Gudang Peralatan Sekolah — Sistem Inventaris",
    page_icon="🏫",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CSS: LATAR BELAKANG BERTEMA GUDANG/SEKOLAH + DESAIN PROFESIONAL
# ============================================================
st.markdown("""
<style>
    .stApp {
        background:
            linear-gradient(rgba(15, 30, 55, 0.72), rgba(15, 30, 55, 0.78)),
            url("https://images.unsplash.com/photo-1580582932707-520aed937b7b?auto=format&fit=crop&w=1920&q=80");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    .glass {
        background: rgba(255, 255, 255, 0.90);
        backdrop-filter: blur(12px);
        border-radius: 16px;
        padding: 22px;
        border: 1px solid rgba(255,255,255,0.4);
        box-shadow: 0 8px 32px rgba(0,0,0,0.28);
        margin-bottom: 18px;
    }
    h1, h2, h3 { font-family: 'Segoe UI', Tahoma, sans-serif; letter-spacing: 0.4px; }
    .kpi-card {
        border-radius: 16px; padding: 20px 22px; color: #1e293b;
        box-shadow: 0 8px 26px rgba(0,0,0,0.25); border-left: 6px solid;
        transition: transform 0.25s ease, box-shadow 0.25s ease;
    }
    .kpi-card:hover { transform: translateY(-5px); box-shadow: 0 14px 34px rgba(0,0,0,0.35); }
    .kpi-label { font-size: 0.78rem; text-transform: uppercase; letter-spacing: 1.2px; font-weight: 700; color: #475569; }
    .kpi-value { font-size: 1.85rem; font-weight: 800; margin-top: 6px; }
    .kpi-blue   { background: linear-gradient(135deg,#e0eafc,#cfdef3); border-color:#2563eb; }
    .kpi-green  { background: linear-gradient(135deg,#d4fc79,#96e6a1); border-color:#16a34a; }
    .kpi-orange { background: linear-gradient(135deg,#ffe259,#ffa751); border-color:#d97706; }
    .kpi-purple { background: linear-gradient(135deg,#e0c3fc,#8ec5fc); border-color:#7c3aed; }
    [data-testid="stSidebar"] { background: linear-gradient(180deg, rgba(15,30,55,0.96), rgba(30,58,100,0.96)); }
    [data-testid="stSidebar"] * { color: #f1f5f9 !important; }
    .stButton>button {
        background: linear-gradient(135deg, #1e3c72, #2a5298); color: white; border: none;
        border-radius: 10px; padding: 10px 18px; font-weight: 600; transition: all 0.25s ease;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #16325c, #1e3c72);
        transform: translateY(-2px); box-shadow: 0 6px 18px rgba(30,60,114,0.45);
    }
    .stTabs [data-baseweb="tab-list"] { gap: 6px; background: rgba(255,255,255,0.85); padding: 8px; border-radius: 12px; }
    .stTabs [data-baseweb="tab"] { border-radius: 8px; padding: 10px 16px; font-weight: 600; }
    [data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; box-shadow: 0 4px 16px rgba(0,0,0,0.18); }
    .algo-card {
        background: rgba(255,255,255,0.95); border-radius: 14px; padding: 18px 22px;
        margin-bottom: 14px; border-left: 6px solid #2563eb; box-shadow: 0 6px 22px rgba(0,0,0,0.2);
    }
    .algo-card h4 { margin: 0 0 6px 0; color: #1e3c72; }
    .algo-card p  { margin: 0; color: #334155; font-size: 0.95rem; }
    .algo-linear    { border-color: #2563eb; }
    .algo-binary    { border-color: #7c3aed; }
    .algo-bubble    { border-color: #d97706; }
    .algo-insertion { border-color: #16a34a; }
</style>
""", unsafe_allow_html=True)

# ============================================================
# DATA UJI (22 PERALATAN SEKOLAH)
# ============================================================
if "peralatan" not in st.session_state:
    st.session_state.peralatan = [
        {"kode": "ALT001", "nama": "Meja Siswa", "kategori": "Furnitur", "harga": 250000, "stok": 40},
        {"kode": "ALT002", "nama": "Kursi Siswa", "kategori": "Furnitur", "harga": 150000, "stok": 45},
        {"kode": "ALT003", "nama": "Meja Guru", "kategori": "Furnitur", "harga": 450000, "stok": 8},
        {"kode": "ALT004", "nama": "Kursi Guru", "kategori": "Furnitur", "harga": 300000, "stok": 10},
        {"kode": "ALT005", "nama": "Papan Tulis Putih", "kategori": "Furnitur", "harga": 500000, "stok": 6},
        {"kode": "ALT006", "nama": "Proyektor LCD", "kategori": "Elektronik", "harga": 4500000, "stok": 4},
        {"kode": "ALT007", "nama": "Laptop Sekolah", "kategori": "Elektronik", "harga": 6500000, "stok": 15},
        {"kode": "ALT008", "nama": "Printer Laser", "kategori": "Elektronik", "harga": 2500000, "stok": 3},
        {"kode": "ALT009", "nama": "Speaker Aktif", "kategori": "Elektronik", "harga": 750000, "stok": 5},
        {"kode": "ALT010", "nama": "Kabel HDMI 5m", "kategori": "Elektronik", "harga": 75000, "stok": 12},
        {"kode": "ALT011", "nama": "Mikroskop Lab", "kategori": "Lab", "harga": 1800000, "stok": 10},
        {"kode": "ALT012", "nama": "Gelas Ukur 500ml", "kategori": "Lab", "harga": 45000, "stok": 25},
        {"kode": "ALT013", "nama": "Tabung Reaksi", "kategori": "Lab", "harga": 35000, "stok": 30},
        {"kode": "ALT014", "nama": "Jas Lab", "kategori": "Lab", "harga": 85000, "stok": 20},
        {"kode": "ALT015", "nama": "Bola Sepak", "kategori": "Olahraga", "harga": 120000, "stok": 12},
        {"kode": "ALT016", "nama": "Bola Basket", "kategori": "Olahraga", "harga": 180000, "stok": 8},
        {"kode": "ALT017", "nama": "Net Bulu Tangkis", "kategori": "Olahraga", "harga": 150000, "stok": 6},
        {"kode": "ALT018", "nama": "Raket Badminton", "kategori": "Olahraga", "harga": 220000, "stok": 14},
        {"kode": "ALT019", "nama": "Sapu Lantai", "kategori": "Kebersihan", "harga": 25000, "stok": 20},
        {"kode": "ALT020", "nama": "Pel Lantai", "kategori": "Kebersihan", "harga": 35000, "stok": 15},
        {"kode": "ALT021", "nama": "Tempat Sampah", "kategori": "Kebersihan", "harga": 45000, "stok": 18},
        {"kode": "ALT022", "nama": "Alat Tulis Kantor (ATK) Paket", "kategori": "ATK", "harga": 50000, "stok": 25},
    ]

if "riwayat" not in st.session_state:
    st.session_state.riwayat = [
        {"tanggal": "2026-12-01 08:30", "jenis": "PEMINJAMAN", "kode": "ALT006",
         "nama_barang": "Proyektor LCD", "nama_orang": "Pak Budi (Guru Matematika)",
         "jumlah": 1, "keterangan": "Presentasi kelas XII IPA"},
        {"tanggal": "2026-12-02 10:15", "jenis": "PENGAMBILAN", "kode": "ALT019",
         "nama_barang": "Sapu Lantai", "nama_orang": "Pak Joko (Petugas)",
         "jumlah": 2, "keterangan": "Pembersihan rutin"},
    ]

# ============================================================
# ALGORITMA WAJIB (MANUAL, TANPA .sort() / sorted())
# ============================================================
def linear_search(data, atribut, kunci):
    kunci_str = str(kunci).lower()
    for i, item in enumerate(data):
        if str(item[atribut]).lower() == kunci_str:
            return item, i
    return None, -1

def bubble_sort(data, atribut, ascending=True):
    arr = [dict(item) for item in data]
    n = len(arr)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            kondisi = arr[j][atribut] > arr[j + 1][atribut] if ascending else arr[j][atribut] < arr[j + 1][atribut]
            if kondisi:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def insertion_sort(data, atribut, ascending=True):
    arr = [dict(item) for item in data]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and ((arr[j][atribut] > key[atribut]) if ascending else (arr[j][atribut] < key[atribut])):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def binary_search(data, atribut, kunci):
    arr = bubble_sort(data, atribut, True)  # WAJIB urut dulu
    if not arr:
        return None, -1
    try:
        kunci_cmp = type(arr[0][atribut])(kunci)
    except (ValueError, TypeError):
        kunci_cmp = kunci
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid][atribut] == kunci_cmp:
            return arr[mid], mid
        elif arr[mid][atribut] < kunci_cmp:
            low = mid + 1
        else:
            high = mid - 1
    return None, -1

# ============================================================
# UTILITAS
# ============================================================
def format_rupiah(n):
    return f"Rp {n:,.0f}".replace(",", ".")

def cari_by_kode(data, kode):
    for i, item in enumerate(data):
        if item["kode"] == kode.upper():
            return item, i
    return None, -1

def waktu_sekarang():
    return datetime.now().strftime("%Y-%m-%d %H:%M")

def buat_audio_penjelasan(nama_algo, teks):
    os.makedirs("audio", exist_ok=True)
    path = os.path.join("audio", f"{nama_algo}.mp3")
    if not os.path.exists(path):
        try:
            tts = gTTS(text=teks, lang='id', slow=False)
            tts.save(path)
        except Exception:
            return None
    return path

def unique_categories(data):
    """Mengambil kategori unik secara manual tanpa sorted()."""
    seen = []
    for item in data:
        if item["kategori"] not in seen:
            seen.append(item["kategori"])
    # urutkan manual (bubble sort sederhana)
    for i in range(len(seen) - 1):
        for j in range(len(seen) - i - 1):
            if seen[j] > seen[j + 1]:
                seen[j], seen[j + 1] = seen[j + 1], seen[j]
    return seen

# ============================================================
# HEADER
# ============================================================
st.markdown("""
<div class="glass" style="text-align:center; padding: 28px;">
    <h1 style="margin:0; color:#1e3c72;">🏫 Gudang Peralatan Sekolah</h1>
    <p style="margin:6px 0 0 0; color:#475569; font-size:1.05rem;">
        Sistem Inventaris & Peminjaman Berbasis Python — Proyek Akhir Struktur Data
    </p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# KPI CARDS
# ============================================================
data = st.session_state.peralatan
riwayat = st.session_state.riwayat

total_barang = len(data)
total_stok = sum(item["stok"] for item in data)
total_nilai = sum(item["harga"] * item["stok"] for item in data)
total_transaksi = len(riwayat)

c1, c2, c3, c4 = st.columns(4)
c1.markdown(f"""
<div class="kpi-card kpi-blue">
    <div class="kpi-label">📦 Total Jenis Barang</div>
    <div class="kpi-value">{total_barang} item</div>
</div>""", unsafe_allow_html=True)
c2.markdown(f"""
<div class="kpi-card kpi-green">
    <div class="kpi-label">📊 Total Stok</div>
    <div class="kpi-value">{total_stok} unit</div>
</div>""", unsafe_allow_html=True)
c3.markdown(f"""
<div class="kpi-card kpi-orange">
    <div class="kpi-label">💰 Total Nilai</div>
    <div class="kpi-value">{format_rupiah(total_nilai)}</div>
</div>""", unsafe_allow_html=True)
c4.markdown(f"""
<div class="kpi-card kpi-purple">
    <div class="kpi-label">📜 Riwayat Transaksi</div>
    <div class="kpi-value">{total_transaksi} transaksi</div>
</div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ============================================================
# TAB UTAMA
# ============================================================
tab_data, tab_crud, tab_cari, tab_sort, tab_transaksi, tab_riwayat, tab_info = st.tabs([
    "📋 Data Barang",
    "✏️ Kelola Data",
    "🔍 Searching",
    "↕️ Sorting",
    "🔄 Transaksi",
    "📜 Riwayat",
    "ℹ️ Info Algoritma"
])

# ---------- TAB DATA ----------
with tab_data:
    st.subheader("📋 Daftar Peralatan Sekolah")
    kategori_list = ["Semua"] + unique_categories(data)
    pilih_kat = st.selectbox("Filter Kategori:", kategori_list, key="filter_kategori")

    data_tampil = data if pilih_kat == "Semua" else [i for i in data if i["kategori"] == pilih_kat]
    if data_tampil:
        rows = []
        for item in data_tampil:
            status = "🔴 Kritis" if item["stok"] < 5 else ("🟡 Menipis" if item["stok"] < 15 else "🟢 Aman")
            rows.append({
                "Kode": item["kode"], "Nama Barang": item["nama"], "Kategori": item["kategori"],
                "Harga": format_rupiah(item["harga"]), "Stok": item["stok"], "Status": status
            })
        st.dataframe(rows, use_container_width=True, hide_index=True)
        st.info(f"Menampilkan **{len(data_tampil)}** dari **{len(data)}** jenis barang.")
    else:
        st.warning("Tidak ada data.")

# ---------- TAB CRUD ----------
with tab_crud:
    sub_t, sub_u, sub_h = st.tabs(["➕ Tambah", "✏️ Ubah", "🗑️ Hapus"])

    with sub_t:
        st.subheader("Tambah Peralatan Baru")
        with st.form("form_tambah"):
            c1, c2 = st.columns(2)
            kode_baru = c1.text_input("Kode Barang", placeholder="ALT023", key="tambah_kode").strip().upper()
            nama_baru = c2.text_input("Nama Peralatan", key="tambah_nama")
            kategori_baru = c1.selectbox("Kategori", ["Furnitur", "Elektronik", "Lab", "Olahraga", "Kebersihan", "ATK"], key="tambah_kategori")
            harga_baru = c2.number_input("Harga (Rp)", min_value=0, step=1000, key="tambah_harga")
            stok_baru = c1.number_input("Stok Awal", min_value=0, step=1, key="tambah_stok")
            submit = st.form_submit_button("➕ Tambah Barang", use_container_width=True)

        if submit:
            if not kode_baru or not nama_baru:
                st.error("❌ Kode dan Nama wajib diisi.")
            elif cari_by_kode(data, kode_baru)[0]:
                st.error(f"❌ Kode {kode_baru} sudah ada.")
            else:
                st.session_state.peralatan.append({
                    "kode": kode_baru, "nama": nama_baru, "kategori": kategori_baru,
                    "harga": int(harga_baru), "stok": int(stok_baru)
                })
                st.success(f"✅ {nama_baru} ({kode_baru}) berhasil ditambahkan.")
                st.rerun()

    with sub_u:
        st.subheader("Ubah Data Peralatan")
        opsi_u = [f"{i['kode']} - {i['nama']}" for i in data]
        pilih_u = st.selectbox("Pilih Barang:", opsi_u, key="ubah_pilih_barang")
        kode_u = pilih_u.split(" - ")[0]
        item_u, _ = cari_by_kode(data, kode_u)

        if item_u:
            with st.form("form_ubah"):
                c1, c2 = st.columns(2)
                nama_u = c1.text_input("Nama", value=item_u["nama"], key="ubah_nama")
                kat_u = c2.selectbox("Kategori",
                    ["Furnitur", "Elektronik", "Lab", "Olahraga", "Kebersihan", "ATK"],
                    index=["Furnitur", "Elektronik", "Lab", "Olahraga", "Kebersihan", "ATK"].index(item_u["kategori"]),
                    key="ubah_kategori"
                )
                harga_u = c1.number_input("Harga", min_value=0, value=item_u["harga"], step=1000, key="ubah_harga")
                stok_u = c2.number_input("Stok", min_value=0, value=item_u["stok"], step=1, key="ubah_stok")
                submit_u = st.form_submit_button("💾 Simpan Perubahan", use_container_width=True)

            if submit_u:
                item_u["nama"] = nama_u
                item_u["kategori"] = kat_u
                item_u["harga"] = int(harga_u)
                item_u["stok"] = int(stok_u)
                st.success(f"✅ Data {kode_u} berhasil diubah.")
                st.rerun()

    with sub_h:
        st.subheader("Hapus Data Peralatan")
        opsi_h = [f"{i['kode']} - {i['nama']}" for i in data]
        pilih_h = st.selectbox("Pilih Barang:", opsi_h, key="hapus_pilih_barang")
        kode_h = pilih_h.split(" - ")[0]

        if st.button(f"🗑️ Hapus {kode_h}", type="primary", key="hapus_btn"):
            item_h, idx_h = cari_by_kode(data, kode_h)
            if item_h:
                st.session_state.peralatan.pop(idx_h)
                st.success(f"✅ {item_h['nama']} berhasil dihapus.")
                st.rerun()

# ---------- TAB SEARCHING ----------
with tab_cari:
    st.subheader("🔍 Pencarian Peralatan")
    c1, c2, c3 = st.columns([2, 2, 3])
    metode = c1.selectbox("Metode:", ["Linear Search", "Binary Search"], key="cari_metode")
    atribut = c2.selectbox("Atribut:", ["kode", "nama"], key="cari_atribut")
    kunci = c3.text_input("Kata Kunci:", placeholder="Contoh: ALT006 atau Proyektor", key="cari_kunci")

    if st.button("🔍 Cari Sekarang", use_container_width=True, key="cari_btn"):
        if not kunci.strip():
            st.warning("Masukkan kata kunci.")
        else:
            if metode == "Linear Search":
                hasil, idx = linear_search(data, atribut, kunci)
            else:
                hasil, idx = binary_search(data, atribut, kunci)

            if hasil:
                st.success(f"✅ Ditemukan dengan **{metode}** pada indeks ke-{idx}")
                st.dataframe([{
                    "Kode": hasil["kode"], "Nama": hasil["nama"], "Kategori": hasil["kategori"],
                    "Harga": format_rupiah(hasil["harga"]), "Stok": hasil["stok"]
                }], use_container_width=True, hide_index=True)
            else:
                st.error(f"❌ Data dengan {atribut} '{kunci}' tidak ditemukan.")

# ---------- TAB SORTING ----------
with tab_sort:
    st.subheader("↕️ Pengurutan Data (Manual)")
    c1, c2, c3 = st.columns(3)
    algo = c1.selectbox("Algoritma:", ["Bubble Sort", "Insertion Sort"], key="sort_algo")
    sort_by = c2.selectbox("Atribut:", ["nama", "harga", "stok"], key="sort_atribut")
    order = c3.selectbox("Arah:", ["Ascending", "Descending"], key="sort_arah")

    if st.button("↕️ Urutkan Sekarang", use_container_width=True, key="sort_btn"):
        asc = (order == "Ascending")
        hasil = bubble_sort(data, sort_by, asc) if algo == "Bubble Sort" else insertion_sort(data, sort_by, asc)
        st.success(f"✅ Diurutkan dengan **{algo}** berdasarkan **{sort_by}** ({order}).")
        st.dataframe([{
            "Kode": h["kode"], "Nama": h["nama"], "Kategori": h["kategori"],
            "Harga": format_rupiah(h["harga"]), "Stok": h["stok"]
        } for h in hasil], use_container_width=True, hide_index=True)

# ---------- TAB TRANSAKSI ----------
with tab_transaksi:
    st.subheader("🔄 Catat Transaksi")
    with st.form("form_transaksi"):
        c1, c2 = st.columns(2)
        jenis = c1.selectbox("Jenis Transaksi:", ["PEMINJAMAN", "PENGAMBILAN", "PENGEMBALIAN", "STOK MASUK"], key="trx_jenis")
        opsi_b = [f"{i['kode']} - {i['nama']} (stok: {i['stok']})" for i in data]
        pilih_b = c2.selectbox("Pilih Barang:", opsi_b, key="trx_barang")
        kode_trx = pilih_b.split(" - ")[0]
        nama_orang = c1.text_input("Nama Peminjam/Pengambil/Petugas", key="trx_nama")
        jumlah = c2.number_input("Jumlah", min_value=1, step=1, key="trx_jumlah")
        ket = st.text_input("Keterangan (opsional)", key="trx_ket")
        submit_trx = st.form_submit_button("🔄 Simpan Transaksi", use_container_width=True)

    if submit_trx:
        item_t, _ = cari_by_kode(data, kode_trx)
        if not item_t:
            st.error("Barang tidak ditemukan.")
        elif not nama_orang.strip():
            st.error("Nama wajib diisi.")
        elif jenis in ("PEMINJAMAN", "PENGAMBILAN") and jumlah > item_t["stok"]:
            st.error(f"Stok tidak cukup! Tersedia: {item_t['stok']}")
        else:
            if jenis in ("PEMINJAMAN", "PENGAMBILAN"):
                item_t["stok"] -= jumlah
            else:
                item_t["stok"] += jumlah
            st.session_state.riwayat.insert(0, {
                "tanggal": waktu_sekarang(), "jenis": jenis, "kode": item_t["kode"],
                "nama_barang": item_t["nama"], "nama_orang": nama_orang,
                "jumlah": int(jumlah), "keterangan": ket or "-"
            })
            st.success(f"✅ {jenis} dicatat. Stok {item_t['nama']} sekarang: {item_t['stok']}")
            st.rerun()

# ---------- TAB RIWAYAT ----------
with tab_riwayat:
    st.subheader("📜 Riwayat Transaksi")
    if not riwayat:
        st.info("Belum ada transaksi.")
    else:
        filter_j = st.multiselect("Filter Jenis:",
            ["PEMINJAMAN", "PENGAMBILAN", "PENGEMBALIAN", "STOK MASUK"],
            default=["PEMINJAMAN", "PENGAMBILAN", "PENGEMBALIAN", "STOK MASUK"],
            key="riwayat_filter")
        rf = [r for r in riwayat if r["jenis"] in filter_j]
        st.dataframe([{
            "Tanggal": r["tanggal"], "Jenis": r["jenis"], "Kode": r["kode"],
            "Nama Barang": r["nama_barang"], "Nama Orang": r["nama_orang"],
            "Jumlah": r["jumlah"], "Keterangan": r["keterangan"]
        } for r in rf], use_container_width=True, hide_index=True)
        st.info(f"Menampilkan **{len(rf)}** dari **{len(riwayat)}** transaksi.")

# ---------- TAB INFO ALGORITMA + AUDIO ----------
with tab_info:
    st.subheader("ℹ️ Penjelasan Algoritma & Audio")
    st.caption("Klik tombol 🔊 pada tiap algoritma untuk mendengar penjelasan singkat (suara Bahasa Indonesia).")

    algoritma_list = [
        ("linear", "🔍 1. Linear Search", "algo-linear",
         "Linear Search adalah algoritma pencarian yang memeriksa setiap elemen data satu per satu dari awal hingga akhir. "
         "Algoritma ini memiliki kompleksitas waktu O(n), sehingga cocok digunakan pada data yang belum terurut.",
         "Linear Search adalah algoritma pencarian yang memeriksa setiap elemen data satu per satu dari awal hingga akhir. "
         "Kompleksitas waktunya adalah O n, sehingga cocok digunakan pada data yang belum terurut."),

        ("binary", "🔍 2. Binary Search", "algo-binary",
         "Binary Search adalah algoritma pencarian efisien dengan kompleksitas O(log n). "
         "Algoritma ini membagi ruang pencarian menjadi dua bagian menggunakan indeks low, high, dan mid. "
         "Syarat wajib: data harus sudah terurut terlebih dahulu sebelum pencarian dilakukan.",
         "Binary Search adalah algoritma pencarian efisien dengan kompleksitas O log n. "
         "Algoritma ini membagi ruang pencarian menjadi dua bagian menggunakan indeks low, high, dan mid. "
         "Syarat wajib, data harus sudah terurut terlebih dahulu sebelum pencarian dilakukan."),

        ("bubble", "↕️ 3. Bubble Sort", "algo-bubble",
         "Bubble Sort adalah algoritma pengurutan yang membandingkan dua elemen bersebelahan dan menukarnya jika urutannya salah. "
         "Proses ini diulang hingga seluruh data terurut. Kompleksitas waktunya O(n kuadrat).",
         "Bubble Sort adalah algoritma pengurutan yang membandingkan dua elemen bersebelahan, dan menukarnya jika urutannya salah. "
         "Proses ini diulang hingga seluruh data terurut. Kompleksitas waktunya adalah O n kuadrat."),

        ("insertion", "↕️ 4. Insertion Sort", "algo-insertion",
         "Insertion Sort adalah algoritma pengurutan yang membangun bagian terurut satu per satu, "
         "dengan menyisipkan setiap elemen ke posisi yang tepat pada bagian kiri yang sudah terurut. "
         "Kompleksitas waktunya juga O(n kuadrat), namun efisien untuk data kecil atau hampir terurut.",
         "Insertion Sort adalah algoritma pengurutan yang membangun bagian terurut satu per satu, "
         "dengan menyisipkan setiap elemen ke posisi yang tepat pada bagian kiri yang sudah terurut. "
         "Kompleksitas waktunya juga O n kuadrat, namun efisien untuk data kecil atau hampir terurut."),
    ]

    for key, judul, kelas, deskripsi, teks_audio in algoritma_list:
        st.markdown(f"""
        <div class="algo-card {kelas}">
            <h4>{judul}</h4>
            <p>{deskripsi}</p>
        </div>
        """, unsafe_allow_html=True)

        col_btn, col_audio = st.columns([1, 4])

        with col_btn:
            if st.button("🔊 Putar", key=f"btn_audio_{key}", use_container_width=True):
                audio_path = buat_audio_penjelasan(key, teks_audio)
                if audio_path:
                    st.session_state[f"audio_{key}"] = audio_path
                else:
                    st.warning("Gagal membuat audio (periksa koneksi internet).")

        with col_audio:
            if f"audio_{key}" in st.session_state:
                st.audio(st.session_state[f"audio_{key}"], format="audio/mp3")

    st.divider()
    st.markdown("""
    ### 📌 Checklist Ketentuan Proyek
    - ✅ Aplikasi terminal Python (`aplikasi_gudang_sekolah.py`)
    - ✅ 22 record data uji
    - ✅ Linear Search & Binary Search manual (dalam `def`)
    - ✅ Bubble Sort & Insertion Sort manual (tanpa `.sort()` / `sorted()`)
    - ✅ Menu CRUD lengkap
    - ✅ Validasi input & pesan data tidak ditemukan
    - ✅ Fitur tambahan: stok masuk, pengambilan, peminjaman, pengembalian, riwayat
    - ✅ **Nilai plus:** Website interaktif + latar belakang bertema + audio penjelasan algoritma
    """)

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown("""
    <h2 style="color:#fff;">📌 Informasi Proyek</h2>
    <p style="color:#cbd5e1; line-height:1.8;">
    <b>Judul:</b> Gudang Peralatan Sekolah<br>
    <b>Tema:</b> Inventaris Barang<br>
    <b>Mata Kuliah:</b> Struktur Data<br>
    <b>Prodi:</b> Teknik Informatika S-1<br>
    <b>Semester:</b> 3 — Tahun 2026
    </p>
    """, unsafe_allow_html=True)

    st.divider()
    st.header("📊 Statistik Cepat")
   
