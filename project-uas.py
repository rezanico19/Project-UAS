"""
PROJECT AKHIR ARSITEKTUR DAN ORGANISASI KOMPUTER
Aplikasi Analisis dan Rekomendasi Arsitektur Komputer - Studi Kasus: KOMPUTER GAMING
Library eksternal: hanya Streamlit.  Seluruh data adalah data simulasi.

Jalankan dengan:  python -m streamlit run app.py
"""

import streamlit as st

# ======================================================================
# SARAH ERLITA 
# ======================================================================
NAMA_DEFAULT = "SARAH ERLITA"
NIM_DEFAULT = "2610255467"
KELAS_DEFAULT = "TPLE019"
KELOMPOK_DEFAULT = "Individu (mandiri)"

st.set_page_config(
    page_title="ARKOM Analyzer - Komputer Gaming",
    page_icon="🎮",
    layout="wide",
)

# ======================================================================
# DATA SIMULASI (urut dari kemampuan terendah ke tertinggi)
# ======================================================================
CPUS = {
    "AMD Ryzen 5 5600": {
        "core": 6, "thread": 12, "clock": "3,5 - 4,4 GHz",
        "arch": "x86-64 (AMD Zen 3)",
        "l1": "32 KB instruksi + 32 KB data per core",
        "l2": "512 KB per core (3 MB total)", "l3": "32 MB (dibagi antar core)",
        "score": 95, "price": 1_800_000,
    },
    "Intel Core i5-12400F": {
        "core": 6, "thread": 12, "clock": "2,5 - 4,4 GHz",
        "arch": "x86-64 (Intel Alder Lake)",
        "l1": "32 KB instruksi + 48 KB data per core",
        "l2": "1,25 MB per core (7,5 MB total)", "l3": "18 MB (dibagi antar core)",
        "score": 100, "price": 2_000_000,
    },
    "AMD Ryzen 7 5700X3D": {
        "core": 8, "thread": 16, "clock": "3,0 - 4,1 GHz",
        "arch": "x86-64 (AMD Zen 3 + 3D V-Cache)",
        "l1": "32 KB instruksi + 32 KB data per core",
        "l2": "512 KB per core (4 MB total)", "l3": "96 MB (3D V-Cache)",
        "score": 125, "price": 3_400_000,
    },
    "Intel Core i7-14700K": {
        "core": 20, "thread": 28, "clock": "3,4 - 5,6 GHz",
        "arch": "x86-64 (Intel Raptor Lake Refresh, hybrid P+E core)",
        "l1": "P-core 32 KB instr + 48 KB data; E-core 64 KB instr + 32 KB data",
        "l2": "28 MB total", "l3": "33 MB (dibagi antar core)",
        "score": 150, "price": 6_000_000,
    },
    "AMD Ryzen 7 7800X3D": {
        "core": 8, "thread": 16, "clock": "4,2 - 5,0 GHz",
        "arch": "x86-64 (AMD Zen 4 + 3D V-Cache)",
        "l1": "32 KB instruksi + 32 KB data per core",
        "l2": "1 MB per core (8 MB total)", "l3": "96 MB (3D V-Cache)",
        "score": 165, "price": 5_500_000,
    },
}

GPUS = {
    "NVIDIA GTX 1650 4GB": {"vram": 4, "pcie": "PCIe 3.0 x16", "score": 40, "price": 2_200_000},
    "NVIDIA RTX 4060 8GB": {"vram": 8, "pcie": "PCIe 4.0 x8", "score": 100, "price": 5_500_000},
    "NVIDIA RTX 4070 Super 12GB": {"vram": 12, "pcie": "PCIe 4.0 x16", "score": 170, "price": 11_000_000},
    "AMD RX 7800 XT 16GB": {"vram": 16, "pcie": "PCIe 4.0 x16", "score": 190, "price": 8_500_000},
    "NVIDIA RTX 4080 Super 16GB": {"vram": 16, "pcie": "PCIe 4.0 x16", "score": 260, "price": 18_000_000},
}

RAMS = {
    "8 GB DDR4-3200": {"cap": 8, "type": "DDR4", "mt": 3200, "price": 400_000},
    "16 GB DDR4-3200": {"cap": 16, "type": "DDR4", "mt": 3200, "price": 700_000},
    "16 GB DDR5-5600": {"cap": 16, "type": "DDR5", "mt": 5600, "price": 1_000_000},
    "32 GB DDR5-6000": {"cap": 32, "type": "DDR5", "mt": 6000, "price": 1_900_000},
    "64 GB DDR5-6000": {"cap": 64, "type": "DDR5", "mt": 6000, "price": 3_800_000},
}

STORAGES = {
    "HDD 1 TB 7200 RPM": {"type": "HDD", "cap": 1000, "speed": 150, "bus": "SATA III (6 Gbps)", "price": 600_000},
    "SSD SATA 512 GB": {"type": "SSD SATA", "cap": 512, "speed": 550, "bus": "SATA III (6 Gbps)", "price": 550_000},
    "SSD NVMe Gen3 512 GB": {"type": "SSD NVMe", "cap": 512, "speed": 3000, "bus": "PCIe 3.0 x4", "price": 600_000},
    "SSD NVMe Gen4 1 TB": {"type": "SSD NVMe", "cap": 1000, "speed": 5000, "bus": "PCIe 4.0 x4", "price": 1_100_000},
    "SSD NVMe Gen4 2 TB": {"type": "SSD NVMe", "cap": 2000, "speed": 7000, "bus": "PCIe 4.0 x4", "price": 2_000_000},
}

# Workload gaming: kebutuhan dasar pada 1080p / 60 FPS (skor = skor simulasi)
WORKLOADS = {
    "AAA Open World": {
        "ram": 32, "storage": 1000, "core": 6, "cpu": 95, "gpu": 80,
        "karakter": "GPU-intensive & Storage-intensive",
        "desc": "Game besar (mis. open world) memakai tekstur resolusi tinggi dan streaming aset terus-menerus.",
    },
    "Esports Kompetitif": {
        "ram": 16, "storage": 250, "core": 6, "cpu": 90, "gpu": 40,
        "karakter": "CPU-intensive & sensitif terhadap latensi",
        "desc": "Game esports mengutamakan FPS sangat tinggi dan frame time stabil.",
    },
    "Simulasi / Strategi": {
        "ram": 32, "storage": 500, "core": 8, "cpu": 140, "gpu": 60,
        "karakter": "CPU-intensive & Memory-intensive",
        "desc": "Game simulasi/strategi memproses banyak unit, AI, dan fisika sehingga membebani CPU dan RAM.",
    },
    "Gaming + Live Streaming": {
        "ram": 32, "storage": 1000, "core": 8, "cpu": 130, "gpu": 110,
        "karakter": "CPU, GPU & Multitasking",
        "desc": "Menjalankan game sekaligus encoding video, chat, dan aplikasi latar belakang.",
    },
}
RESOLUSI = {"1080p (Full HD)": 1.0, "1440p (QHD)": 1.7, "4K (UHD)": 3.2}
TARGET_FPS = {60: 1.0, 120: 1.4, 144: 1.55, 240: 2.0}

SKENARIO = {
    "Ringan": {"CPU": 20, "RAM": 30, "GPU": 25, "Storage I/O": 15},
    "Sedang": {"CPU": 65, "RAM": 75, "GPU": 70, "Storage I/O": 50},
    "Berat": {"CPU": 95, "RAM": 90, "GPU": 97, "Storage I/O": 88},
}

KOMP = ["CPU", "RAM", "GPU", "Storage I/O"]
MAP = {  # komponen -> (kunci konfigurasi, daftar data, kunci kapasitas)
    "CPU": ("cpu", CPUS, "score"),
    "RAM": ("ram", RAMS, "cap"),
    "GPU": ("gpu", GPUS, "score"),
    "Storage I/O": ("storage", STORAGES, "speed"),
}
SUPPORT_AWAL = 3_000_000  # estimasi motherboard, PSU, casing, pendingin
SUPPORT_C = 4_000_000

TEKS = {
    "CPU": {
        "penyebab": "Game memproses logika, AI, fisika, dan draw call; jumlah core/clock/cache CPU tidak mencukupi.",
        "dampak": "FPS turun, stutter, dan frame time tidak stabil (CPU bound).",
        "rekomendasi": "Pilih CPU dengan core, clock, atau cache lebih besar (mis. seri X3D), tutup aplikasi latar belakang, dan turunkan pengaturan simulasi/jumlah NPC.",
    },
    "RAM": {
        "penyebab": "Kapasitas RAM kurang untuk aset game, sistem operasi, dan aplikasi latar (browser, Discord), sehingga memakai paging ke storage.",
        "dampak": "Stutter, loading lama, bahkan game crash atau tertutup sendiri.",
        "rekomendasi": "Tambah RAM ke 32 GB dual-channel dan aktifkan profil XMP/EXPO agar memory bus berjalan pada kecepatan penuh.",
    },
    "GPU": {
        "penyebab": "Resolusi, pengaturan grafis, atau ray tracing melebihi kemampuan GPU, atau VRAM hampir penuh.",
        "dampak": "FPS rendah, artefak grafis, tekstur terlambat muncul (pop-in).",
        "rekomendasi": "Turunkan resolusi/pengaturan grafis, aktifkan DLSS/FSR, atau upgrade GPU dengan VRAM lebih besar.",
    },
    "Storage I/O": {
        "penyebab": "Penyimpanan lambat (HDD/SSD SATA) atau hampir penuh, sedangkan game melakukan streaming aset besar.",
        "dampak": "Loading panjang, tekstur pop-in, dan stutter saat berpindah area.",
        "rekomendasi": "Gunakan SSD NVMe, pindahkan game ke SSD, dan sisakan minimal 20% ruang kosong.",
    },
}

# ======================================================================
# FUNGSI BANTU
# ======================================================================
def rp(x):
    return "Rp" + f"{int(x):,}".replace(",", ".")


def klasifikasi(v):
    """Klasifikasi simulasi: 0-69 Normal, 70-84 Warning, 85-100 Critical."""
    if v < 70:
        return "Normal"
    elif v < 85:
        return "Warning"
    else:
        return "Critical"


def tampil_status(nama, v):
    s = klasifikasi(v)
    if s == "Normal":
        st.success(f"{nama}: {v}% - Normal")
    elif s == "Warning":
        st.warning(f"{nama}: {v}% - Warning (mendekati batas kapasitas)")
    else:
        st.error(f"{nama}: {v}% - Critical (potensi bottleneck)")


def kebutuhan(workload, resolusi, fps):
    w = WORKLOADS[workload]
    gm = RESOLUSI[resolusi]
    fm = TARGET_FPS[fps]
    return {
        "ram": w["ram"],
        "storage": w["storage"],
        "core": w["core"],
        "cpu_score": round(w["cpu"] * (1 + (fm - 1) * 0.6)),
        "gpu_score": round(w["gpu"] * gm * fm),
    }


def memenuhi_satu(komp, nama, req):
    if komp == "CPU":
        return CPUS[nama]["score"] >= req["cpu_score"] and CPUS[nama]["core"] >= req["core"]
    elif komp == "RAM":
        return RAMS[nama]["cap"] >= req["ram"]
    elif komp == "GPU":
        return GPUS[nama]["score"] >= req["gpu_score"]
    else:
        return STORAGES[nama]["cap"] >= req["storage"]


def naik_tier(daftar, sekarang, kunci, langkah):
    hasil = sekarang
    for _ in range(langkah):
        for nama in daftar:
            if daftar[nama][kunci] > daftar[hasil][kunci]:
                hasil = nama
                break
    return hasil


def kapasitas(c):
    return {k: MAP[k][1][c[MAP[k][0]]][MAP[k][2]] for k in KOMP}


def estimasi_usage(c, base_c, base_usage):
    cap = kapasitas(c)
    cb = kapasitas(base_c)
    return {k: max(1, min(100, round(base_usage[k] * cb[k] / cap[k]))) for k in KOMP}


def total_biaya(c, support):
    return (CPUS[c["cpu"]]["price"] + GPUS[c["gpu"]]["price"]
            + RAMS[c["ram"]]["price"] + STORAGES[c["storage"]]["price"] + support)


def buat_alternatif(cfg, usage, status, req):
    # Alternatif B: upgrade hanya komponen yang Critical / belum memenuhi kebutuhan
    cfg_b = dict(cfg)
    for komp in KOMP:
        kc, daftar, kunci = MAP[komp]
        nama = cfg[kc]
        if status[komp] == "Critical" or not memenuhi_satu(komp, nama, req):
            nama = naik_tier(daftar, nama, kunci, 1)
            for _ in range(4):
                if memenuhi_satu(komp, nama, req):
                    break
                nama = naik_tier(daftar, nama, kunci, 1)
        cfg_b[kc] = nama

    # Alternatif C: performa tinggi (CPU & GPU naik 2 tingkat, RAM & storage naik 1 tingkat)
    langkah = {"CPU": 2, "GPU": 2, "RAM": 1, "Storage I/O": 1}
    cfg_c = dict(cfg)
    for komp in KOMP:
        kc, daftar, kunci = MAP[komp]
        cfg_c[kc] = naik_tier(daftar, cfg[kc], kunci, langkah[komp])

    daftar_alt = [
        ("A - Awal", cfg, SUPPORT_AWAL),
        ("B - Upgrade", cfg_b, SUPPORT_AWAL),
        ("C - Performa", cfg_c, SUPPORT_C),
    ]
    hasil = []
    for kode, c, sup in daftar_alt:
        u = estimasi_usage(c, cfg, usage)
        s = {k: klasifikasi(u[k]) for k in KOMP}
        m = {k: memenuhi_satu(k, c[MAP[k][0]], req) for k in KOMP}
        tidak = sum(1 for k in KOMP if not m[k])
        crit = sum(1 for k in KOMP if s[k] == "Critical")
        warn = sum(1 for k in KOMP if s[k] == "Warning")
        biaya = total_biaya(c, sup)
        skor = tidak * 1000 + crit * 100 + warn * 10 + max(u.values()) / 10 + biaya / 1_000_000_000
        hasil.append({
            "kode": kode, "cfg": c, "support": sup, "usage": u, "status": s,
            "met": m, "tidak": tidak, "crit": crit, "warn": warn,
            "biaya": biaya, "skor": skor,
        })
    return hasil


def pilih_rekomendasi(alts, anggaran):
    dalam = [a for a in alts if a["biaya"] <= anggaran]
    if dalam:
        return min(dalam, key=lambda a: a["skor"]), True
    return min(alts, key=lambda a: a["biaya"]), False


def bandwidth_memori(r):
    return r["mt"] * 8 * 2 / 1000  # MT/s x 8 byte x 2 channel


# ======================================================================
# SIDEBAR: IDENTITAS, MENU, PENGATURAN
# ======================================================================
MENU = [
    "Dashboard", "Kebutuhan Sistem", "Spesifikasi Hardware",
    "I/O dan Interconnection", "Analisis Performa", "Bottleneck",
    "Alternatif Arsitektur", "Rekomendasi",
]

with st.sidebar:
    st.markdown("## ARKOM ANALYZER")
    st.subheader("Identitas mahasiswa")
    nama = st.text_input("Nama", NAMA_DEFAULT)
    nim = st.text_input("NIM", NIM_DEFAULT)
    kelas = st.text_input("Kelas", KELAS_DEFAULT)
    kelompok = st.text_input("Anggota kelompok", KELOMPOK_DEFAULT)
    st.caption("Teknik Informatika S-1 | Universitas Pamulang")

    menu = st.radio("Menu", MENU)
    st.divider()

    st.subheader("Pengaturan kebutuhan sistem")
    anggaran = st.number_input("Anggaran (Rp)", min_value=3_000_000, max_value=200_000_000,
                               value=15_000_000, step=500_000)
    workload = st.selectbox("Jenis workload", list(WORKLOADS))
    resolusi = st.selectbox("Resolusi target", list(RESOLUSI))
    fps = st.selectbox("Target FPS", list(TARGET_FPS))
    skenario = st.selectbox("Skenario penggunaan hardware",
                            ["Ringan", "Sedang", "Berat", "Input Manual"], index=1)

    if skenario == "Input Manual":
        st.caption("Input persentase penggunaan hardware")
        usage = {
            "CPU": st.slider("CPU (%)", 0, 100, 65),
            "RAM": st.slider("RAM (%)", 0, 100, 92),
            "GPU": st.slider("GPU (%)", 0, 100, 70),
            "Storage I/O": st.slider("Storage I/O (%)", 0, 100, 38),
        }
    else:
        usage = dict(SKENARIO[skenario])

    with st.expander("Konfigurasi hardware saat ini", expanded=True):
        cpu_nama = st.selectbox("CPU", list(CPUS), index=list(CPUS).index("Intel Core i5-12400F"))
        gpu_nama = st.selectbox("GPU", list(GPUS), index=list(GPUS).index("NVIDIA RTX 4060 8GB"))
        ram_nama = st.selectbox("RAM", list(RAMS), index=list(RAMS).index("16 GB DDR4-3200"))
        sto_nama = st.selectbox("Storage", list(STORAGES), index=list(STORAGES).index("SSD NVMe Gen3 512 GB"))

# ======================================================================
# PERHITUNGAN UTAMA
# ======================================================================
nama = nama.strip() or "-"
nim = nim.strip() or "-"
cfg = {"cpu": cpu_nama, "gpu": gpu_nama, "ram": ram_nama, "storage": sto_nama}
status = {k: klasifikasi(usage[k]) for k in KOMP}
req = kebutuhan(workload, resolusi, fps)
memenuhi = {k: memenuhi_satu(k, cfg[MAP[k][0]], req) for k in KOMP}
alts = buat_alternatif(cfg, usage, status, req)
terpilih, dalam_anggaran = pilih_rekomendasi(alts, anggaran)
label_skenario = skenario if skenario != "Input Manual" else "Manual"


def header():
    st.title("Computer Architecture Analyzer")
    st.caption("Project Akhir Arsitektur dan Organisasi Komputer | Komputer Gaming")
    st.info("Seluruh angka performa, spesifikasi contoh, dan harga adalah data simulasi, bukan monitoring langsung.")


def footer():
    st.divider()
    st.caption(f"Developed by {nama} | {nim} | Python & Streamlit")


def blok_metric():
    kolom = st.columns(4)
    for i, k in enumerate(KOMP):
        with kolom[i]:
            st.metric(k, f"{usage[k]}%")
            st.progress(usage[k] / 100)
            st.caption(status[k])


def ringkas_cfg(c, sup):
    cpu, gpu, ram, sto = CPUS[c["cpu"]], GPUS[c["gpu"]], RAMS[c["ram"]], STORAGES[c["storage"]]
    return {
        "CPU": f"{c['cpu']} ({cpu['core']}C/{cpu['thread']}T)",
        "GPU": f"{c['gpu']}",
        "RAM": c["ram"],
        "Storage": c["storage"],
        "Biaya": rp(total_biaya(c, sup)),
    }


# ======================================================================
# HALAMAN
# ======================================================================
if menu == "Dashboard":
    header()
    if nama == NAMA_DEFAULT or nim == NIM_DEFAULT:
        st.warning("Isi Nama, NIM, dan Kelas Anda di sidebar (atau ubah konstanta di bagian atas app.py).")
    st.subheader(f"{nama} | {nim}")
    st.caption(f"Kelas: {kelas} | Anggota: {kelompok} | Studi kasus: Komputer Gaming | "
               f"Workload: {workload} | Anggaran: {rp(anggaran)} | Skenario: {label_skenario}")

    blok_metric()

    st.subheader("Grafik performa hardware")
    st.bar_chart({"Penggunaan (%)": {k: usage[k] for k in KOMP}})

    st.subheader("Hasil analisis")
    for k in KOMP:
        tampil_status(k, usage[k])
    if memenuhi["RAM"] and memenuhi["CPU"] and memenuhi["GPU"] and memenuhi["Storage I/O"]:
        st.success("Konfigurasi saat ini memenuhi kebutuhan minimum workload yang dipilih.")
    else:
        kurang = ", ".join(k for k in KOMP if not memenuhi[k])
        st.warning(f"Konfigurasi saat ini belum memenuhi kebutuhan minimum pada: {kurang}.")
    footer()

elif menu == "Kebutuhan Sistem":
    header()
    st.subheader("Identifikasi kebutuhan sistem")
    w = WORKLOADS[workload]
    st.table([
        {"Parameter": "Studi kasus", "Kebutuhan": "Komputer Gaming"},
        {"Parameter": "Jenis workload", "Kebutuhan": workload},
        {"Parameter": "Karakter workload", "Kebutuhan": w["karakter"]},
        {"Parameter": "Resolusi target", "Kebutuhan": resolusi},
        {"Parameter": "Target FPS", "Kebutuhan": f"{fps} FPS"},
        {"Parameter": "Anggaran", "Kebutuhan": rp(anggaran)},
        {"Parameter": "RAM minimum", "Kebutuhan": f"{req['ram']} GB"},
        {"Parameter": "Storage minimum", "Kebutuhan": f"{req['storage']} GB"},
        {"Parameter": "Core minimum", "Kebutuhan": f"{req['core']}"},
        {"Parameter": "Skor CPU minimum (simulasi)", "Kebutuhan": f"{req['cpu_score']}"},
        {"Parameter": "Skor GPU minimum (simulasi)", "Kebutuhan": f"{req['gpu_score']}"},
    ])
    st.write(w["desc"])
    st.write("GPU memproses rendering grafis, CPU menjalankan logika game, RAM menyimpan data aktif, "
             "dan storage menangani loading aset.")
    st.caption("Estimasi kebutuhan dihitung otomatis dari workload, resolusi, dan target FPS; "
               "ubah pilihan di sidebar untuk melihat perubahannya.")
    footer()

elif menu == "Spesifikasi Hardware":
    header()
    cpu, gpu, ram, sto = CPUS[cpu_nama], GPUS[gpu_nama], RAMS[ram_nama], STORAGES[sto_nama]
    st.subheader("Spesifikasi konfigurasi awal")
    st.table([
        {"Komponen": "CPU", "Spesifikasi": cpu_nama},
        {"Komponen": "Arsitektur", "Spesifikasi": cpu["arch"]},
        {"Komponen": "Core / Thread", "Spesifikasi": f"{cpu['core']} / {cpu['thread']}"},
        {"Komponen": "Clock", "Spesifikasi": cpu["clock"]},
        {"Komponen": "Cache L1", "Spesifikasi": cpu["l1"]},
        {"Komponen": "Cache L2", "Spesifikasi": cpu["l2"]},
        {"Komponen": "Cache L3", "Spesifikasi": cpu["l3"]},
        {"Komponen": "RAM", "Spesifikasi": f"{ram['cap']} GB {ram['type']}, {ram['mt']} MT/s"},
        {"Komponen": "Storage", "Spesifikasi": f"{sto['type']} {sto['cap']} GB"},
        {"Komponen": "Kecepatan baca/tulis", "Spesifikasi": f"{sto['speed']:,} MB/s (asumsi)".replace(",", ".")},
        {"Komponen": "GPU", "Spesifikasi": f"{gpu_nama} (VRAM {gpu['vram']} GB)"},
    ])
    st.caption("Cache L1 paling dekat dengan core, L2 menyimpan data tambahan, "
               "dan L3 umumnya dibagi antar core. Ubah komponen di sidebar > Konfigurasi hardware saat ini.")

    st.subheader("Kesesuaian dengan kebutuhan")
    st.table([
        {"Komponen": "CPU", "Dimiliki": f"{cpu['core']} core, skor {cpu['score']}",
         "Kebutuhan": f"{req['core']} core, skor {req['cpu_score']}",
         "Status": "Terpenuhi" if memenuhi["CPU"] else "Belum terpenuhi"},
        {"Komponen": "RAM", "Dimiliki": f"{ram['cap']} GB", "Kebutuhan": f"{req['ram']} GB",
         "Status": "Terpenuhi" if memenuhi["RAM"] else "Belum terpenuhi"},
        {"Komponen": "GPU", "Dimiliki": f"skor {gpu['score']}", "Kebutuhan": f"skor {req['gpu_score']}",
         "Status": "Terpenuhi" if memenuhi["GPU"] else "Belum terpenuhi"},
        {"Komponen": "Storage", "Dimiliki": f"{sto['cap']} GB", "Kebutuhan": f"{req['storage']} GB",
         "Status": "Terpenuhi" if memenuhi["Storage I/O"] else "Belum terpenuhi"},
    ])

    st.subheader("Estimasi biaya (simulasi)")
    st.table([
        {"Komponen": "CPU", "Harga": rp(cpu["price"])},
        {"Komponen": "GPU", "Harga": rp(gpu["price"])},
        {"Komponen": "RAM", "Harga": rp(ram["price"])},
        {"Komponen": "Storage", "Harga": rp(sto["price"])},
        {"Komponen": "Motherboard, PSU, casing, pendingin", "Harga": rp(SUPPORT_AWAL)},
        {"Komponen": "TOTAL", "Harga": rp(total_biaya(cfg, SUPPORT_AWAL))},
    ])
    footer()

elif menu == "I/O dan Interconnection":
    header()
    ram, sto, gpu = RAMS[ram_nama], STORAGES[sto_nama], GPUS[gpu_nama]
    bw = bandwidth_memori(ram)

    st.subheader("Hubungan antar komponen")
    if sto["type"] == "SSD NVMe":
        jalur_sto = f'CPU -> Storage [label="{sto["bus"]}"];'
    else:
        jalur_sto = f'Chipset -> Storage [label="SATA III"];'
    dot = (
        "digraph G { rankdir=TB; node [shape=ellipse, fontsize=11]; "
        f'Storage [label="{sto["type"]}"]; GPU [label="GPU"]; '
        'CPU -> Cache [label="L1/L2/L3"]; '
        'CPU -> RAM [label="Memory Bus"]; '
        f'CPU -> GPU [label="{gpu["pcie"]}"]; '
        f"{jalur_sto} "
        'CPU -> Chipset [label="DMI"]; '
        'Chipset -> USB; Chipset -> SATA; Chipset -> Jaringan; }'
    )
    st.graphviz_chart(dot)

    kolom = st.columns(3)
    kolom[0].metric("Bandwidth memory (dual-channel)", f"{bw:.1f} GB/s")
    kolom[1].metric("Kecepatan storage", f"{sto['speed']:,} MB/s".replace(",", "."))
    kolom[2].metric("Jalur GPU", gpu["pcie"])

    st.table([
        {"Interkoneksi": "Memory Bus", "Fungsi": "CPU - RAM",
         "Keterangan": f"{ram['type']} {ram['mt']} MT/s dual-channel = {ram['mt']} x 8 byte x 2 = {bw:.1f} GB/s"},
        {"Interkoneksi": "PCIe", "Fungsi": "CPU - GPU dan SSD NVMe",
         "Keterangan": f"GPU: {gpu['pcie']}; Storage: {sto['bus']}"},
        {"Interkoneksi": "SATA", "Fungsi": "SSD SATA / HDD",
         "Keterangan": "SATA III 6 Gbps, maksimum sekitar 600 MB/s"},
        {"Interkoneksi": "USB", "Fungsi": "Periferal input/output",
         "Keterangan": "Mouse, keyboard, headset, controller (USB 3.x)"},
        {"Interkoneksi": "Ethernet", "Fungsi": "Jaringan game online",
         "Keterangan": "Gigabit / 2,5G Ethernet; memengaruhi ping/latensi"},
    ])
    st.caption("Diagram menyesuaikan konfigurasi yang dipilih di sidebar.")
    footer()

elif menu == "Analisis Performa":
    header()
    st.subheader(f"Analisis performa - skenario {label_skenario}")
    blok_metric()

    st.subheader("Grafik performa hardware")
    st.bar_chart({"Penggunaan (%)": {k: usage[k] for k in KOMP}})

    st.subheader("Perbandingan tiga skenario")
    st.table([
        {"Skenario": s, **{k: f"{SKENARIO[s][k]}%" for k in KOMP}} for s in SKENARIO
    ])
    st.line_chart({
        k: {f"{i + 1}. {s}": SKENARIO[s][k] for i, s in enumerate(SKENARIO)} for k in KOMP
    })
    tertinggi = max(KOMP, key=lambda k: usage[k])
    st.write(f"Pada skenario {label_skenario}, beban tertinggi ada pada **{tertinggi}** ({usage[tertinggi]}%).")
    st.caption("GPU ditambahkan sebagai komponen kunci pada komputer gaming (nilai simulasi).")
    footer()

elif menu == "Bottleneck":
    header()
    st.subheader("Deteksi potensi bottleneck")
    for k in KOMP:
        tampil_status(k, usage[k])
        if status[k] != "Normal":
            st.markdown(f"**Penyebab:** {TEKS[k]['penyebab']}")
            st.markdown(f"**Dampak:** {TEKS[k]['dampak']}")
            st.markdown(f"**Rekomendasi:** {TEKS[k]['rekomendasi']}")

    utama = max(KOMP, key=lambda k: usage[k])
    if status[utama] == "Critical":
        st.error(f"Potensi bottleneck utama: {utama} ({usage[utama]}%).")
    elif status[utama] == "Warning":
        st.warning(f"Belum critical, namun {utama} ({usage[utama]}%) perlu diawasi.")
    else:
        st.success("Tidak ada potensi bottleneck pada skenario ini.")
    st.caption("Ambang simulasi: 0-69% Normal, 70-84% Warning, 85-100% Critical. "
               "Ambang ini bukan bukti pasti bottleneck perangkat nyata; validasi dengan pengujian nyata sebelum upgrade.")

    st.subheader("Laporan tiga skenario pengujian")
    tabs = st.tabs(list(SKENARIO))
    for tab, s in zip(tabs, SKENARIO):
        with tab:
            data = SKENARIO[s]
            baris = []
            for k in KOMP:
                st_k = klasifikasi(data[k])
                if st_k == "Normal":
                    baris.append({
                        "Komponen": k, "Penggunaan": f"{data[k]}%", "Status": st_k,
                        "Penyebab": f"Beban masih sesuai kapasitas {k}.",
                        "Dampak": "Tidak ada gangguan berarti.",
                        "Rekomendasi": "Pertahankan dan pantau saat beban meningkat.",
                    })
                else:
                    baris.append({
                        "Komponen": k, "Penggunaan": f"{data[k]}%", "Status": st_k,
                        "Penyebab": TEKS[k]["penyebab"], "Dampak": TEKS[k]["dampak"],
                        "Rekomendasi": TEKS[k]["rekomendasi"],
                    })
            st.table(baris)
            dom = max(KOMP, key=lambda k: data[k])
            if klasifikasi(data[dom]) == "Critical":
                st.error(f"Skenario {s}: potensi bottleneck pada {dom} ({data[dom]}%).")
            elif klasifikasi(data[dom]) == "Warning":
                st.warning(f"Skenario {s}: {dom} ({data[dom]}%) mendekati batas kapasitas.")
            else:
                st.success(f"Skenario {s}: seluruh komponen Normal.")
    footer()

elif menu == "Alternatif Arsitektur":
    header()
    st.subheader("Perbandingan alternatif")
    tabel = []
    for a in alts:
        r = ringkas_cfg(a["cfg"], a["support"])
        tabel.append({
            "Alternatif": a["kode"], "CPU": r["CPU"], "GPU": r["GPU"], "RAM": r["RAM"],
            "Storage": r["Storage"], "Biaya": r["Biaya"],
            "Status anggaran": "Sesuai" if a["biaya"] <= anggaran else "Melebihi",
            "Kebutuhan": "Terpenuhi" if a["tidak"] == 0 else f"{a['tidak']} belum",
        })
    st.table(tabel)

    kiri, kanan = st.columns(2)
    with kiri:
        st.caption("Biaya total (Rp)")
        st.bar_chart({"Biaya (Rp)": {a["kode"]: a["biaya"] for a in alts}})
    with kanan:
        st.caption("Estimasi penggunaan hardware (%)")
        st.bar_chart({a["kode"]: a["usage"] for a in alts})

    st.table([
        {"Alternatif": a["kode"], **{k: f"{a['usage'][k]}% ({a['status'][k]})" for k in KOMP}} for a in alts
    ])
    termurah = min(alts, key=lambda a: a["biaya"])
    st.write(f"Alternatif paling ekonomis: **{termurah['kode']}** ({rp(termurah['biaya'])}). "
             "Estimasi penggunaan dihitung dari perbandingan kapasitas terhadap konfigurasi awal (A).")
    st.caption("Alternatif B otomatis meng-upgrade komponen yang Critical atau belum memenuhi kebutuhan; "
               "C menaikkan CPU dan GPU dua tingkat serta RAM dan storage satu tingkat.")
    footer()

else:  # Rekomendasi
    header()
    st.subheader("Rekomendasi solusi")
    for k in KOMP:
        tampil_status(k, usage[k])
        if status[k] != "Normal":
            st.write(TEKS[k]["rekomendasi"])
    st.caption("Ambang simulasi: 0-69% Normal, 70-84% Warning, 85-100% Critical.")

    t = terpilih
    c = t["cfg"]
    if dalam_anggaran:
        st.success(f"Konfigurasi terpilih: {t['kode']}")
    else:
        st.error(f"Anggaran {rp(anggaran)} tidak cukup untuk alternatif mana pun. "
                 f"Opsi termurah: {t['kode']}.")
    st.write(f"CPU: {c['cpu']}")
    st.write(f"GPU: {c['gpu']}")
    st.write(f"RAM: {c['ram']}")
    st.write(f"Storage: {c['storage']}")
    st.write(f"Total biaya: {rp(t['biaya'])}")
    sisa = anggaran - t["biaya"]
    if sisa >= 0:
        st.write(f"Sisa anggaran: {rp(sisa)}")
    else:
        st.write(f"Kekurangan anggaran: {rp(-sisa)}")

    alasan = []
    if t["biaya"] <= anggaran:
        alasan.append("biaya masih dalam anggaran")
    if t["tidak"] == 0:
        alasan.append("seluruh kebutuhan minimum workload terpenuhi")
    else:
        alasan.append(f"{t['tidak']} komponen belum memenuhi kebutuhan minimum")
    if t["crit"] == 0 and t["warn"] == 0:
        alasan.append("estimasi seluruh komponen berstatus Normal")
    elif t["crit"] == 0:
        alasan.append("tidak ada komponen Critical")
    else:
        alasan.append(f"{t['crit']} komponen masih Critical")
    puncak = max(KOMP, key=lambda k: t["usage"][k])
    alasan.append(f"estimasi beban tertinggi {puncak} {t['usage'][puncak]}%")
    st.write("Alasan: " + "; ".join(alasan) + ".")

    st.caption("Tips: aktifkan XMP/EXPO, pasang RAM dual-channel, pastikan PSU dan pendingin memadai, "
               "dan pindahkan game ke SSD NVMe. Validasi dengan pengujian nyata sebelum upgrade.")

    if st.button("Buat ringkasan laporan"):
        ringkasan = (
            f"RINGKASAN - Komputer Gaming\n"
            f"Nama/NIM/Kelas : {nama} / {nim} / {kelas}\n"
            f"Kelompok       : {kelompok}\n"
            f"Workload       : {workload}, {resolusi}, {fps} FPS\n"
            f"Anggaran       : {rp(anggaran)}\n"
            f"Skenario       : {label_skenario} -> "
            + ", ".join(f"{k} {usage[k]}% ({status[k]})" for k in KOMP) + "\n"
            f"Rekomendasi    : {t['kode']} | {c['cpu']} | {c['gpu']} | {c['ram']} | {c['storage']}\n"
            f"Total biaya    : {rp(t['biaya'])}\n"
            f"Catatan        : seluruh angka adalah data simulasi."
        )
        st.success("Ringkasan berhasil dibuat.")
        st.code(ringkasan, language="text")
    footer()