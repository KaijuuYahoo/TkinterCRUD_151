import sqlite3
import tkinter as tk
import tkinter.messagebox as msg
from tkinter import ttk

def koneksi():
    con = sqlite3.connect("input_nilai_siswa.db")
    return con

def create_table():
    con = koneksi()
    cur = con.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS siswa (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Biologi INTEGER,
            Fisika INTEGER,
            Inggris INTEGER,
            Fakultas TEXT
        )
    """
    )
    con.commit()
    con.close()

def insertnama(Name : str, Biologi: int, Fisika: int, Inggris: int, Fakultas : str) -> int:
    con = koneksi()
    cur = con.cursor()
    cur.execute("INSERT INTO siswa (Name, Biologi, Fisika, Inggris, Fakultas) VALUES (?, ?, ?, ?, ?)",(Name, Biologi, Fisika, Inggris, Fakultas))
    con.commit()
    rowid = cur.lastrowid
    con.close()
    return rowid

def readnama():
    con = koneksi()
    cur = con.cursor()
    cur.execute("SELECT ID, Name, Biologi, Fisika, Inggris, Fakultas FROM siswa ORDER BY ID")
    rows = cur.fetchall()
    con.close()
    return rows

def prediksi(bio,fisika,inggris):
    if bio > fisika and bio > inggris :
            return "Kedokteran"
    elif fisika > bio and fisika > inggris :
            return "Teknik"
    elif inggris > bio and inggris > fisika :
            return "Bahasa"
    elif bio == inggris :
        return "Bahasa / Kedokteran"
    elif inggris == fisika :
        return "Teknik / Bahasa"
    elif bio == fisika :
        return "Kedokteran / Teknik"
    elif bio == fisika == inggris :
        return "Kedokteran / Teknik / Bahasa"

create_table()

class Prediksi(tk.Tk):
    def __init__(self) :
        super().__init__()
        self.title("Aplikasi Prediksi Fakultas")
        self.configure(bg="#000000")

        frm = tk.Frame(self, bg="#ffffff", padx=12, pady=12)
        frm.pack(padx=16, pady=12, fill="x")

        tk.Label(frm, text="Nama:", bg="#ffffff").grid(row=0, column=0, sticky="w")
        self.ent_name = tk.Entry(frm, width=30)
        self.ent_name.grid(row=0, column=1, sticky="w", padx=6, pady=6)

        tk.Label(frm, text="Biologi:", bg="#ffffff").grid(row=1, column=0, sticky="w")
        self.ent_bio = tk.Entry(frm, width=30)
        self.ent_bio.grid(row=1, column=1, sticky="w", padx=6, pady=6)

        tk.Label(frm, text="Fisika:", bg="#ffffff").grid(row=2, column=0, sticky="w")
        self.ent_fisika = tk.Entry(frm, width=30)
        self.ent_fisika.grid(row=2, column=1, sticky="w", padx=6, pady=6)

        tk.Label(frm, text="Inggris", bg="#ffffff").grid(row=3, column=0, sticky="w")
        self.ent_inggris = tk.Entry(frm, width=30)
        self.ent_inggris.grid(row=3, column=1, sticky="w", padx=6, pady=6)

        btn_frame = tk.Frame(frm, bg="#ffffff")
        btn_frame.grid(row=5, column=0, columnspan=2, pady=(6,0))

        self.btn_add = tk.Button(btn_frame, text="Submit", width=10, command=self.insertdata)
        self.btn_add.pack(side="left", padx=6)
        self.btn_refresh = tk.Button(btn_frame, text="Refresh", width=10, command=self.readdata)
        self.btn_refresh.pack(side="left", padx=6)

        cols = ("ID" ,"Name", "Biologi", "Fisika", "Inggris", "Fakultas")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=12)
        self.tree.heading("ID", text="ID")
        self.tree.column("ID", width=50, anchor="center")
        self.tree.heading("Name", text="Nama")
        self.tree.column("Name", width=350)
        self.tree.heading("Biologi", text="Biologi")
        self.tree.column("Biologi", width=80, anchor="center")
        self.tree.heading("Fisika", text="Fisika")
        self.tree.column("Fisika", width=80, anchor="center")
        self.tree.heading("Inggris", text="Inggris")
        self.tree.column("Inggris", width=80, anchor="center")
        self.tree.heading("Fakultas", text="Fakultas")
        self.tree.column("Fakultas", width=80, anchor="center")
        self.tree.pack(padx=16, pady=(0,12), fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        self.readdata()

    def clear_inputs(self):
        self.ent_name.delete(0, tk.END)
        self.ent_bio.delete(0, tk.END)
        self.ent_fisika.delete(0, tk.END)
        self.ent_inggris.delete(0, tk.END)

    def validate_inputs(self):
        name = self.ent_name.get().strip()
        bio_str = self.ent_bio.get().strip()
        fisika_str = self.ent_fisika.get().strip()
        inggris_str = self.ent_inggris.get().strip()
        if not name or not bio_str or not fisika_str or not inggris_str:
            msg.showwarning("Peringatan", "semua input tidak boleh kosong.")
            return None
        try:
            bio = int(bio_str)
            fisika = int(fisika_str)
            inggris = int(inggris_str)
            if bio < 0 and bio > 100 or fisika < 0 and bio > 100 or inggris < 0 and inggris > 100:
                raise ValueError
        except ValueError:
            msg.showerror("Salah", "Nilai harus diatas 0 dan dibawah 101")
            return None
        return name, bio, fisika, inggris

    def insertdata(self):
        val = self.validate_inputs()
        if not val:
            return
        name, bio, fisika, inggris = val

        fakultas = prediksi(bio,fisika,inggris)

        try:
            new_id = insertnama(name, bio, fisika, inggris, fakultas)
            msg.showinfo("Sukses", f"Data disimpan (id={new_id}).")
            self.readdata()
            self.clear_inputs()
        except Exception as e:
            msg.showerror("DB Error", str(e))

    def on_tree_select(self, event):
        sel = self.tree.selection()
        if not sel:
            return
        item = self.tree.item(sel[0])
        _, name, bio, fisika, inggris = item["values"]
        self.ent_name.insert(0, name)
        self.ent_bio.insert(0, str(bio))
        self.ent_fisika.insert(0, str(fisika))
        self.ent_inggris.insert(0, str(inggris))

    def readdata(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            rows = readnama()
            for r in rows:
                self.tree.insert("", tk.END, values=r)
        except Exception as e:
            msg.showerror("DB Error", str(e))

if __name__ == "__main__":
    app = Prediksi()
    app.mainloop()