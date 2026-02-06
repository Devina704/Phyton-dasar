import tkinter as tk
from tkinter import ttk
from datetime import datetime
import math

# ===== Konstanta =====
BIAYA_PER_JAM = 2000

# ===== Fungsi =====
def hitung_biaya():
    try:
        masuk = datetime.strptime(entry_masuk.get(), "%H:%M")
        keluar = datetime.strptime(entry_keluar.get(), "%H:%M")
        durasi = (keluar - masuk).seconds / 3600
        jam = math.ceil(durasi)
        biaya = jam * BIAYA_PER_JAM
        entry_biaya.delete(0, tk.END)
        entry_biaya.insert(0, biaya)

        tree_keluar.insert("", "end",
            values=(entry_plat.get(), entry_masuk.get(), entry_keluar.get(), biaya))
    except:
        entry_biaya.delete(0, tk.END)
        entry_biaya.insert(0, "Error")

# ===== Window =====
root = tk.Tk()
root.title("Aplikasi Parkir Kelompok 6")
root.geometry("900x450")

# ===== Input =====
tk.Label(root, text="Cari NoPol").place(x=20, y=20)
tk.Entry(root, width=20).place(x=120, y=20)
tk.Button(root, text="Cari").place(x=280, y=18)

tk.Label(root, text="No Plat Polisi").place(x=20, y=60)
entry_plat = tk.Entry(root, width=25)
entry_plat.place(x=150, y=60)

tk.Label(root, text="Waktu Masuk (HH:MM)").place(x=20, y=90)
entry_masuk = tk.Entry(root, width=25)
entry_masuk.place(x=150, y=90)

tk.Label(root, text="Waktu Keluar (HH:MM)").place(x=20, y=120)
entry_keluar = tk.Entry(root, width=25)
entry_keluar.place(x=150, y=120)

tk.Label(root, text="Biaya").place(x=20, y=150)
entry_biaya = tk.Entry(root, width=25)
entry_biaya.place(x=150, y=150)

tk.Button(root, text="Button", command=hitung_biaya).place(x=150, y=180)

# ===== Biaya Per Jam =====
tk.Label(root, text="Biaya Per Jam", fg="red", font=("Arial", 14, "bold")).place(x=500, y=30)
tk.Label(root, text="Rp. 2.000", fg="red", font=("Arial", 26, "bold")).place(x=480, y=60)

# ===== Tabel =====
tk.Label(root, text="List Pelanggan Urut Terakhir Keluar", fg="blue").place(x=20, y=230)
tree_keluar = ttk.Treeview(root, columns=("plat","masuk","keluar","biaya"), show="headings", height=6)
for col in ("plat","masuk","keluar","biaya"):
    tree_keluar.heading(col, text=col.title())
tree_keluar.place(x=20, y=260)

tk.Label(root, text="List Pelanggan Banyak Bayar", fg="blue").place(x=450, y=230)
tree_bayar = ttk.Treeview(root, columns=("plat","masuk","keluar","biaya"), show="headings", height=6)
for col in ("plat","masuk","keluar","biaya"):
    tree_bayar.heading(col, text=col.title())
tree_bayar.place(x=450, y=260)

root.mainloop()
