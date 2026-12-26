import base64, contextlib, hashlib, html, io, json, math, os, re
import numpy as np
import streamlit as st

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MPLBACKEND", "Agg")
st.set_page_config(page_title="Cari Berita Teknologi", page_icon="🔎", layout="wide")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@600;700&family=IBM+Plex+Sans:wght@400;600&display=swap');
.stApp{background:#F6F9FD radial-gradient(#B9CBE8 1px,transparent 1px) 0 0/22px 22px}
header[data-testid="stHeader"]{background:transparent}
.stApp p,.stApp input,.stApp label{font-family:'IBM Plex Sans',sans-serif}
h1,h2,h3{font-family:'Chakra Petch',sans-serif!important;color:#0B1F4D}
section[data-testid="stSidebar"]{background:#fff;border-right:2px solid #0B1F4D}
.hero{background:#fff;border:2px solid #0B1F4D;box-shadow:8px 8px 0 #1746A2;padding:22px 26px;margin-bottom:26px;clip-path:polygon(0 0,100% 0,100% 100%,0 100%);border-radius:2px 28px 2px 2px}
.hero h1{margin:0;padding:0;font-size:2.5rem;line-height:1.1}
.hero p{margin:10px 0 0;color:#3D5075}
.stTextInput [data-testid="stTextInputRootElement"]{border:2px solid #0B1F4D;border-radius:3px;background:#fff}
.stTextInput input{background:#fff;font-size:1.1rem}
.stButton button{background:#fff;border:1.5px solid #1746A2;border-radius:2px 14px 2px 2px;min-height:64px}
.stButton button:hover{background:#1746A2;color:#fff;box-shadow:4px 4px 0 #FF6B2C}
.hasil{background:#fff;border:1.5px solid #0B1F4D;border-radius:2px 22px 2px 2px;padding:16px 20px;margin-top:14px}
.hasil a{font:700 1.25rem 'Chakra Petch',sans-serif;color:#0B1F4D;text-decoration:none}
.hasil a:hover{color:#1746A2;text-decoration:underline}
.no{display:inline-block;background:#1746A2;color:#fff;font:700 1rem 'Chakra Petch';padding:1px 10px;margin-right:10px}
.bar{height:6px;background:#E3ECF8;margin:10px 0 4px}
.bar i{display:block;height:6px;background:linear-gradient(90deg,#1746A2,#19B5C9)}
.info{font-size:.85rem;color:#52648A}
mark{background:#FFD9C7;color:inherit;padding:0 2px}
.stApp{background:radial-gradient(900px 600px at 8% 0%,#BDEBFF 0,transparent 60%),radial-gradient(800px 600px at 100% 10%,#E3CCFF 0,transparent 60%),radial-gradient(800px 500px at 60% 100%,#FFD9C4 0,transparent 60%),#F7F9FF}
.stApp::before{content:"";position:fixed;inset:0;pointer-events:none;background:linear-gradient(#3151d81a 1px,transparent 1px) 0 0/44px 44px,linear-gradient(90deg,#3151d81a 1px,transparent 1px) 0 0/44px 44px}
.block-container{max-width:1180px;padding-top:3rem}
section[data-testid="stSidebar"]{background:#ffffffb3;backdrop-filter:blur(14px);border:0;box-shadow:6px 0 30px #3151d822}
.hero{display:flex;align-items:center;gap:20px;clip-path:none;border:1px solid #fff;border-radius:28px;padding:34px 44px;background:#ffffffa8;backdrop-filter:blur(16px);box-shadow:0 30px 70px -25px #4338ca66}
.hero>div{flex:1}
.hero h1{font-size:clamp(2.4rem,5vw,4.2rem);background:linear-gradient(95deg,#1D4ED8,#7C3AED 50%,#EA580C);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.hero p{font-size:1.1rem;max-width:46ch}
.hero img{width:min(300px,32%)}
.chip{display:inline-block;margin:18px 10px 0 0;padding:8px 16px;border-radius:30px;background:#fff;box-shadow:0 6px 18px -8px #4338ca88;color:#3D5075}
.chip b{color:#4338CA;font-size:1.15rem;margin-right:6px}
.stTextInput [data-testid="stTextInputRootElement"]{border:3px solid transparent;border-radius:40px;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(90deg,#06B6D4,#6366F1,#F97316) border-box;box-shadow:0 16px 40px -18px #4f46e5aa}
.stTextInput [data-testid="stTextInputRootElement"]>div{background:transparent;height:auto}
[data-testid="stTextInputRootElement"]{height:auto!important}
.stTextInput input{background:transparent;padding:16px 24px;font-size:1.2rem}
.stButton button{border:0;border-radius:18px;background:#fff;box-shadow:0 12px 28px -14px #4338ca99;transition:.2s}
.stButton button:hover{transform:translateY(-3px);background:linear-gradient(95deg,#2563EB,#7C3AED);color:#fff;box-shadow:0 18px 32px -12px #7c3aedaa}
.hasil{border:1px solid #fff;border-radius:20px;background:#ffffffcc;box-shadow:0 18px 40px -22px #3730a388}
.no{border-radius:10px;background:linear-gradient(135deg,#2563EB,#7C3AED)}
.bar,.bar i{height:8px;border-radius:8px}
.bar i{background:linear-gradient(90deg,#06B6D4,#6366F1,#F97316)}
</style>""", unsafe_allow_html=True)


def peta(skor):
    """Radar: titik makin dekat ke pusat = makin mirip dengan query."""
    lo, hi = min(skor), max(skor)
    p = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 320">',
         '<rect width="320" height="320" fill="#fff"/>']
    p += [f'<circle cx="160" cy="160" r="{r}" fill="none" stroke="#B9CBE8"/>' for r in (50, 95, 140)]
    for n, v in enumerate(skor, 1):
        r = 45 + 95 * (hi - v) / ((hi - lo) or 1)
        t = 2 * math.pi * (n - 1) / len(skor) - math.pi / 2
        x, y = 160 + r * math.cos(t), 160 + r * math.sin(t)
        p.append(f'<line x1="160" y1="160" x2="{x:.0f}" y2="{y:.0f}" stroke="#19B5C9" stroke-dasharray="3 4"/>'
                 f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="#1746A2"/>'
                 f'<text x="{x:.0f}" y="{y + 4:.0f}" text-anchor="middle" fill="#fff" font-size="12" font-family="sans-serif">{n}</text>')
    p.append('<circle cx="160" cy="160" r="10" fill="#FF6B2C"/></svg>')
    data = base64.b64encode("".join(p).encode()).decode()
    return f'<img src="data:image/svg+xml;base64,{data}" style="width:100%;max-width:340px;display:block;margin:auto;border:2px solid #0B1F4D">'


def simpan_embedding(asli):
    """Embedding artikel disimpan ke file, jadi cukup dihitung sekali."""
    def encode(teks, prefix):
        if prefix != "passage: ":
            return asli(teks, prefix)
        teks = list(teks)
        sidik = hashlib.sha1("\n".join(teks).encode()).hexdigest()[:10]
        berkas = f"data/embedding_{sidik}.npy"
        if os.path.exists(berkas):
            return np.load(berkas)
        vektor = asli(teks, prefix)
        np.save(berkas, vektor)
        return vektor
    return encode


@st.cache_resource(show_spinner="Menyiapkan model dan embedding (beberapa menit saat pertama kali)...")
def muat():
    """Menjalankan sel inti notebook, sehingga hasil app sama dengan notebook."""
    with open("Tugas_3_Semantic_Search.ipynb", encoding="utf-8") as f:
        sel = [c for c in json.load(f)["cells"] if c["cell_type"] == "code"]
    g = {"display": lambda *a, **k: None}
    with contextlib.redirect_stdout(io.StringIO()):
        for c in sel:
            src = "".join(c["source"])
            if "import ipywidgets" in src:   # berhenti sebelum prototipe lama
                break
            if "def cari(" in src:           # ambil fungsi pencarian, lalu selesai
                exec(src, g)
                break
            src = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith(("%", "!")))
            exec(src, g)
            if "def encode(" in src:
                g["encode"] = simpan_embedding(g["encode"])
    return g


def sorot(teks, query):
    aman = html.escape(teks)
    kata = [re.escape(w) for w in re.findall(r"\w+", query) if len(w) > 2]
    if kata:
        aman = re.sub(rf"(?i)\b({'|'.join(kata)})\b", r"<mark>\1</mark>", aman)
    return aman


def orbit():
    p = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300"><style>g{transform-origin:150px 150px;animation:p linear infinite}'
         '@keyframes p{to{transform:rotate(360deg)}}@media(prefers-reduced-motion:reduce){g{animation:none}}</style>']
    for r, detik, warna, n in ((55, 14, "#06B6D4", 3), (95, 24, "#7C3AED", 4), (135, 38, "#F97316", 5)):
        p.append(f'<g style="animation-duration:{detik}s"><circle cx="150" cy="150" r="{r}" fill="none" stroke="{warna}" stroke-opacity=".35" stroke-width="2"/>')
        for i in range(n):
            t = 2 * math.pi * i / n + r
            x, y = 150 + r * math.cos(t), 150 + r * math.sin(t)
            p.append(f'<line x1="150" y1="150" x2="{x:.0f}" y2="{y:.0f}" stroke="{warna}" stroke-opacity=".25"/><circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{warna}"/>')
        p.append('</g>')
    p.append('<circle cx="150" cy="150" r="24" fill="#1D4ED8"/><circle cx="146" cy="146" r="8" fill="none" stroke="#fff" stroke-width="3"/><path d="M152 152l8 8" stroke="#fff" stroke-width="3"/></svg>')
    return "data:image/svg+xml;base64," + base64.b64encode("".join(p).encode()).decode()


st.markdown('<div class="hero"><div><h1>Cari berita teknologi</h1><p>Tanya pakai bahasa sehari-hari. Artikel detikINET '
            'diurutkan menurut kedekatan vektornya dengan pertanyaanmu.</p><span class="chip"><b>4</b>metode pencarian</span>'
            '<span class="chip"><b>28</b>query uji</span><span class="chip"><b>0,869</b>MAP Hybrid RRF</span></div>'
            f'<img src="{orbit()}" alt=""></div>', unsafe_allow_html=True)

with st.sidebar:
    metode = st.radio("Metode pencarian", ["Semantic", "Hybrid RRF", "BM25", "TF-IDF"])
    k = st.slider("Jumlah hasil", 5, 10, 5)

contoh = ["listrik padam total di Kepulauan Riau", "kenapa memori komputer makin mahal", "blackout batam"]
label = ["Listrik padam di Kepri", "Memori makin mahal", "Blackout Batam"]
for kolom, teks, nama in zip(st.columns(3), contoh, label):
    if kolom.button(nama, use_container_width=True):
        st.session_state.q = teks
query = st.text_input("Kata kunci atau pertanyaan", key="q", placeholder="contoh: ponsel baru dengan kamera bagus")

if not query.strip():
    st.info("Ketik pertanyaan atau pilih salah satu contoh di atas.")
    st.stop()

g = muat()
hasil = g["cari"](query, metode, k)
semua_sem = g["semantic"].search(query, g["N"])
cosine = {d: (s, i) for d, s, i in semua_sem}

tab1, tab2 = st.tabs(["Hasil", "Bandingkan metode"])
with tab1:
    if not hasil:
        st.warning("Tidak ada kata yang cocok. Coba metode Semantic atau ganti kata.")
    kiri, kanan = st.columns([2, 3], gap="large")
    if hasil:
        with kiri:
            st.markdown(peta([cosine[d][0] for d, _ in hasil]), unsafe_allow_html=True)
            st.caption("Titik oranye adalah query. Nomor = peringkat hasil. Makin dekat ke pusat, makin tinggi "
                       "cosine similarity (jarak diskalakan di antara hasil yang tampil).")
    with kanan:
        for r, (d, skor) in enumerate(hasil, 1):
            doc = g["dfi"].loc[d]
            cos, i = cosine[d]
            potongan = g["chunks"].teks[i]
            info = f"Dokumen {d}, cosine similarity {cos:.4f}"
            if metode != "Semantic":
                info += f", skor {metode} {skor:.4f}"
            st.markdown(
                f'<div class="hasil"><span class="no">{r}</span><a href="{html.escape(doc["url"])}" target="_blank">{html.escape(doc["title"])}</a>'
                f'<div class="bar"><i style="width:{max(0, min(cos, 1)) * 100:.0f}%"></i></div>'
                f'<div class="info">{info}</div><p>{sorot(potongan[:300], query)}...</p></div>',
                unsafe_allow_html=True)
            with st.expander("Baca potongan yang paling mirip"):
                st.write(potongan)
with tab2:
    st.write("Judul pada peringkat yang sama menurut tiap metode.")
    tabel = {}
    for m in g["METODE"]:
        judul = [g["dfi"].loc[d, "title"] for d, _ in g["cari"](query, m, k)]
        tabel[m] = judul + ["-"] * (k - len(judul))
    st.table({"Peringkat": list(range(1, k + 1)), **tabel})
