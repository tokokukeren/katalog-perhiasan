import streamlit as st
import pandas as pd
import re

# 1. Pengaturan Halaman Toko
st.set_page_config(page_title="Toko Perhiasan Saya", layout="wide", page_icon="💎")

# Header Toko
st.title("🛍️ Selamat Datang di Toko Online Kami")
st.markdown("Silakan lihat-lihat koleksi perhiasan emas dan berlian terbaik kami.")
st.markdown("---")

# 2. Membaca Data Produk dari Excel (KATALOG.xlsx)
@st.cache_data
def ambil_data_produk():
    df = pd.read_excel("KATALOG.xlsx")
    # Fungsi untuk menghapus spasi gaib di awal/akhir nama kolom Excel
    df.columns = df.columns.str.strip()
    return df

try:
    df_produk = ambil_data_produk()

    # 3. Fitur Filter Kategori di Samping (Sidebar)
    st.sidebar.header("🔍 Filter Produk")
    kategori_unik = df_produk["KATEGORI"].unique()
    pilihan_kategori = st.sidebar.selectbox("Pilih Kategori:", options=["Semua"] + list(kategori_unik))

    # Proses Penyaringan
    if pilihan_kategori != "Semua":
        df_tampil = df_produk[df_produk["KATEGORI"] == pilihan_kategori]
    else:
        df_tampil = df_produk

    # 4. Menampilkan Produk dalam Bentuk Grid (3 Kolom per Baris)
    kolom_per_baris = 3
    
    for i in range(0, len(df_tampil), kolom_per_baris):
        batch_produk = df_tampil.iloc[i:i+kolom_per_baris]
        cols = st.columns(kolom_per_baris)
        
        for idx, (_, produk) in enumerate(batch_produk.iterrows()):
            with cols[idx]:
                
                # --- LOGIKA BERSIHKAN LINK GOOGLE DRIVE ---
                link_asli = str(produk["URL_FOTO"])
                link_gambar_direct = link_asli
                
                # Jika link mengandung link drive / usercontent
                if "googleusercontent.com" in link_asli or "drive.google.com" in link_asli:
                    # Menggunakan regex untuk memotong ID file otomatis yang ada di link Anda
                    match = re.search(r'([a-zA-Z0-9_-]{33,})', link_asli)
                    if match:
                        file_id = match.group(1)
                        # Mengubah paksa ke format direct download docs.google
                        link_gambar_direct = f"https://docs.google.com/uc?export=view&id={file_id}"
                
                # Tampilkan Foto Produk ke Halaman Website
                try:
                    st.image(link_gambar_direct, use_container_width=True)
                except Exception as e:
                    st.warning("⚠️ Gagal memuat gambar")

                # Nama dan Harga Produk
                st.subheader(produk["NAMA_PRODUK"])
                st.write(f"**Kategori:** {produk['KATEGORI']}")
                st.write(f"**Harga:** Rp {produk['HARGA']:,.0f}")
                
                # Deskripsi Singkat
                with st.expander("Lihat Detail Produk"):
                    st.write(produk["DESKRIPSI"])
                
                # Tombol WA
                pesan_wa = f"Halo, saya tertarik dengan produk *{produk['NAMA_PRODUK']}*"
                link_wa = f"https://wa.me/628123456789?text={pesan_wa.replace(' ', '%20')}"
                st.link_button("📲 Tanya via WhatsApp", link_wa, use_container_width=True)
                st.markdown("<br>", unsafe_allow_html=True)

except Exception as e:
    st.error(f"Gagal memuat katalog produk. Error: {e}")
    st.info("Pastikan baris paling atas Excel Anda tertulis persis: NAMA_PRODUK, KATEGORI, HARGA, DESKRIPSI, URL_FOTO")
