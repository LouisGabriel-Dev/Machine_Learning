import pandas as pd

data_orders = {
    "order_id": ["ORD001", "ORD002", "ORD003", "ORD004", "ORD005", "ORD006"],
    "sku": ["CAS-FAST", "CAS-FAST", "HEADSET-BT", "CASING-PRO", "HEADSET-BT", "CAS-FAST"],
    "qty": [1,2,3,4,5,6],
    "harga_jual": [30000,30000,30000,30000,30000,30000],
    "diskon_seller":[0,0,0,0,0,0],
    "status":["Selesai","Selesai","Selesai","Selesai","Retur", "Selesai"]
}

data_hpp = {
    "sku": ["CAS-FAST", "HEADSET-BT", "CASING-PRO"],
    "hpp": [5000,6000,7000],
    "biaya_packing":[2500,2600,2700]
}

df_orders = pd.DataFrame(data_orders)
df_hpp = pd.DataFrame(data_hpp)

df_merge = pd.merge(df_orders, df_hpp, on="sku", how="left")

df_merge["omzet_kotor"] =df_merge["qty"] * df_merge["harga_jual"] - df_merge["diskon_seller"]
df_merge["biaya_admin"] = 0.05 * df_merge["omzet_kotor"] + 1250
df_merge["total_modal"] = df_merge["hpp"] * df_merge["qty"] + df_merge["biaya_packing"]
df_merge["laba_bersih"] = df_merge["omzet_kotor"] - df_merge["biaya_admin"] - df_merge["total_modal"]

df_selesai = df_merge[df_merge["status"] == "Selesai"]
rekap_sku = df_selesai.groupby("sku")[["qty", "omzet_kotor", "laba_bersih"]].sum()

rekap_sku["bep_roas_riil"] = ((rekap_sku["omzet_kotor"]/rekap_sku["laba_bersih"]) * 1.11).round(2)
rekap_sku = rekap_sku.sort_values(by = "laba_bersih", ascending=False)
rekap_sku.to_excel("audit_profit_dummy.xlsx")