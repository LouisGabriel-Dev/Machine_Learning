import pandas as pd

# 1. Data Dummy (dibuat realistis seperti toko aksesoris HP)
data_orders = {
    "order_id": ["ORD001", "ORD002", "ORD003", "ORD004", "ORD005", "ORD006", "ORD007"],
    "sku": ["CAS-FAST", "CAS-FAST", "HEADSET-BT", "CASING-PRO", "HEADSET-BT", "CAS-FAST", "CASING-PRO"],
    "qty": [2, 3, 2, 5, 1, 4, 6],
    "harga_jual": [65000, 65000, 120000, 25000, 120000, 65000, 25000],
    "diskon_seller": [0, 5000, 10000, 15000, 0, 0, 18000],
    "status": ["Selesai", "Selesai", "Selesai", "Selesai", "Retur", "Selesai", "Selesai"]
}

data_hpp = {
    "sku": ["CAS-FAST", "HEADSET-BT", "CASING-PRO"],
    "hpp": [32000, 68000, 18000],
    "biaya_packing": [2500, 3000, 2000]
}

df_orders = pd.DataFrame(data_orders)
df_hpp = pd.DataFrame(data_hpp)

# 2. Gabungkan data pesanan dengan HPP
df = pd.merge(df_orders, df_hpp, on="sku", how="left")

# 3. Hitung metrik keuangan (asumsi potongan marketplace 2026: admin 8% + proses Rp1.250 + PPh 22 0,5%)
df["omzet_bersih"] = (df["qty"] * df["harga_jual"]) - df["diskon_seller"]
df["total_potongan"] = (0.085 * df["omzet_bersih"]) + 1250
df["total_modal"] = (df["hpp"] * df["qty"]) + df["biaya_packing"]
df["laba_bersih"] = df["omzet_bersih"] - df["total_potongan"] - df["total_modal"]

# 4. Saring pesanan selesai & rekap per SKU
df_selesai = df[df["status"] == "Selesai"]
rekap_sku = df_selesai.groupby("sku")[["qty", "omzet_bersih", "total_potongan", "laba_bersih"]].sum().reset_index()

# 5. Hitung Margin (%) dan BEP ROAS Riil (+ PPN Iklan 11%)
rekap_sku["margin_persen"] = ((rekap_sku["laba_bersih"] / rekap_sku["omzet_bersih"]) * 100).round(1)
rekap_sku["bep_roas_riil"] = ((rekap_sku["omzet_bersih"] / rekap_sku["laba_bersih"]) * 1.11).round(2)

# Urutkan dari laba terbesar ke terkecil
rekap_sku = rekap_sku.sort_values(by="laba_bersih", ascending=False)

# 6. Ubah nama kolom agar ramah dibaca klien
rekap_sku = rekap_sku.rename(columns={
    "sku": "SKU",
    "qty": "Qty Terjual",
    "omzet_bersih": "Omzet Bersih (Rp)",
    "total_potongan": "Potongan Marketplace (Rp)",
    "laba_bersih": "Laba Bersih (Rp)",
    "margin_persen": "Margin (%)",
    "bep_roas_riil": "BEP ROAS Riil (x)"
})

# 7. Ekspor ke Excel tanpa kolom index
rekap_sku.to_excel("audit_profit_dummy.xlsx", index=False)
print(rekap_sku)