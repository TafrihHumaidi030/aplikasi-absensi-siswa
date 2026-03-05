import tkinter as tk
from tkinter import ttk, messagebox

data_absensi = []

# ================= LOGIN =================
def cek_login():
    username = entry_user.get()
    password = entry_pass.get()

    if username == "admin" and password == "123":
        login_frame.pack_forget()
        dashboard_frame.pack()
    else:
        messagebox.showerror("Login Gagal", "Username atau Password salah")

# ================= MENU ABSENSI =================
def buka_absensi():
    dashboard_frame.pack_forget()
    absensi_frame.pack()

def kembali_dashboard():
    absensi_frame.pack_forget()
    dashboard_frame.pack()

# ================= SIMPAN DATA =================
def simpan_data():
    nama = entry_nama.get()
    status = status_var.get()

    if nama == "":
        messagebox.showwarning("Peringatan", "Nama tidak boleh kosong")
        return

    data_absensi.append((nama, status))
    tabel.insert("", "end", values=(nama, status))

    entry_nama.delete(0, tk.END)

# ================= HAPUS DATA =================
def hapus_data():
    selected = tabel.selection()

    if not selected:
        messagebox.showwarning("Pilih Data", "Pilih data yang ingin dihapus")
        return

    tabel.delete(selected)

# ================= WINDOW =================
app = tk.Tk()
app.title("Aplikasi Absensi Siswa")
app.geometry("500x400")
app.configure(bg="#E3F2FD")

# ================= LOGIN FRAME =================
login_frame = tk.Frame(app, bg="#E3F2FD")

judul = tk.Label(login_frame, text="LOGIN SISTEM", font=("Arial",16), bg="#E3F2FD")
judul.pack(pady=10)

tk.Label(login_frame, text="Username", bg="#E3F2FD").pack()
entry_user = tk.Entry(login_frame)
entry_user.pack()

tk.Label(login_frame, text="Password", bg="#E3F2FD").pack()
entry_pass = tk.Entry(login_frame, show="*")
entry_pass.pack()

tk.Button(login_frame, text="Login", bg="#2196F3", fg="white", command=cek_login).pack(pady=10)

login_frame.pack()

# ================= DASHBOARD =================
dashboard_frame = tk.Frame(app, bg="#E3F2FD")

tk.Label(dashboard_frame, text="DASHBOARD", font=("Arial",16), bg="#E3F2FD").pack(pady=20)

tk.Button(dashboard_frame, text="Menu Absensi", width=20, bg="#2196F3", fg="white", command=buka_absensi).pack(pady=10)

tk.Button(dashboard_frame, text="Logout", width=20, bg="red", fg="white", command=lambda:[dashboard_frame.pack_forget(), login_frame.pack()]).pack(pady=10)

# ================= ABSENSI =================
absensi_frame = tk.Frame(app, bg="#E3F2FD")

tk.Label(absensi_frame, text="ABSENSI SISWA", font=("Arial",16), bg="#E3F2FD").pack(pady=10)

tk.Label(absensi_frame, text="Nama Siswa", bg="#E3F2FD").pack()

entry_nama = tk.Entry(absensi_frame)
entry_nama.pack()

status_var = tk.StringVar()
status_var.set("Hadir")

tk.Radiobutton(absensi_frame, text="Hadir", variable=status_var, value="Hadir", bg="#E3F2FD").pack()
tk.Radiobutton(absensi_frame, text="Izin", variable=status_var, value="Izin", bg="#E3F2FD").pack()
tk.Radiobutton(absensi_frame, text="Sakit", variable=status_var, value="Sakit", bg="#E3F2FD").pack()
tk.Radiobutton(absensi_frame, text="Sakit", variable=status_var, value="Alpha", bg="#E3F2FD").pack()

# tombol
frame_tombol = tk.Frame(absensi_frame, bg="#E3F2FD")
frame_tombol.pack(pady=10)

tk.Button(frame_tombol, text="Simpan", bg="#4CAF50", fg="white", command=simpan_data).grid(row=0, column=0, padx=5)
tk.Button(frame_tombol, text="Hapus", bg="red", fg="white", command=hapus_data).grid(row=0, column=1, padx=5)
tk.Button(frame_tombol, text="Kembali", command=kembali_dashboard).grid(row=0, column=2, padx=5)

# tabel
tabel = ttk.Treeview(absensi_frame, columns=("Nama","Status"), show="headings")
tabel.heading("Nama", text="Nama")
tabel.heading("Status", text="Status")
tabel.pack(pady=10)

app.mainloop()