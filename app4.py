from flask import Flask, render_template
from flask import request, redirect

import mysql.connector

app = Flask(__name__)

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="data pengambilan modul"
)

@app.route("/")
def home():

    cursor = conn.cursor()

    sql = "SELECT * FROM data_pengambilan_modul"

    cursor.execute(sql)

    data = cursor.fetchall()

    return render_template(
        "index4.html",
        data=data
    )


# ==========================================================
# KODE BARU PERTEMUAN 4
# ROUTE UNTUK MENYIMPAN DATA
# ==========================================================
@app.route("/simpan", methods=["POST"])
def simpan():

    # ==========================================
    # Mengambil data dari Form HTML
    # ==========================================
    No = request.form["No"]
    Nama = request.form["Nama"]
    Nim = request.form['NIM']
    Prodi = request.form["Prodi"]
    Tanggal_pengambilan = request.form["Tanggal_pengambilan"]
    Nama_Modul = request.form["Nama_modul"]


    # ==========================================
    # Membuat Cursor
    # ==========================================
    cursor = conn.cursor()

    # ==========================================
    # Query INSERT
    # Menambahkan data ke tabel kelas_pagi
    # ==========================================
    sql = """
    INSERT INTO data_pengambilan_modul
    (
        No,
        Nama,
        NIM,
        Prodi,
        Tanggal_pengambilan,
        Nama_modul
    )
    VALUES
    (
        %s,
        %s,
        %s,
        %s,
        %s,
        %s
    )
    """

    value = (
        No,
        Nama,
        Nim,
        Prodi,
        Tanggal_pengambilan,
        Nama_Modul
    )

    # ==========================================
    # Menjalankan Query
    # ==========================================
    cursor.execute(sql, value)

    # ==========================================
    # Menyimpan Perubahan ke Database
    # ==========================================
    conn.commit()

    # ==========================================
    # Kembali ke Halaman Utama
    # ==========================================
    return redirect("/")


# ==========================================================
# KODE BARU PERTEMUAN 4
# ROUTE MEMBATALKAN INPUT
# (Opsional untuk latihan mahasiswa)
# ==========================================================
@app.route("/batal")
def batal():

    return redirect("/")


# ==========================================================
# MENJALANKAN APLIKASI
# (SAMA SEPERTI PERTEMUAN 3)
# ==========================================================
if __name__ == "__main__":

    app.run(debug=True)

