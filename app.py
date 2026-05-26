from flask import Flask, render_template, request
import sqlite3
import math

app = Flask(__name__)

# =========================
# DATABASE
# =========================

conn = sqlite3.connect(
    "database.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS riwayat(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hasil TEXT
)
""")

conn.commit()

# =========================
# RIWAYAT
# =========================

riwayat = []

# =========================
# HALAMAN UTAMA
# =========================

@app.route("/", methods=["GET", "POST"])
def home():

    hasil = ""

    try:

        if request.method == "POST":

            kategori = request.form["kategori"]

            # =========================
            # ARITMATIKA
            # =========================

            if kategori == "aritmatika":

                angka1 = float(
                    request.form["angka1"]
                )

                angka2 = float(
                    request.form["angka2"]
                )

                operasi = request.form["operasi"]

                if operasi == "+":

                    hasil = angka1 + angka2

                elif operasi == "-":

                    hasil = angka1 - angka2

                elif operasi == "*":

                    hasil = angka1 * angka2

                elif operasi == "/":

                    if angka2 == 0:

                        hasil = (
                            "Error: tidak bisa dibagi 0"
                        )

                    else:

                        hasil = angka1 / angka2

                elif operasi == "pangkat":

                    hasil = angka1 ** angka2

                elif operasi == "akar":

                    if angka1 < 0:

                        hasil = (
                            "Error: akar negatif"
                        )

                    else:

                        hasil = angka1 ** 0.5

                elif operasi == "modulus":

                    hasil = angka1 % angka2

                elif operasi == "floor":

                    hasil = angka1 // angka2

                riwayat.append(
                    f"Aritmatika: {hasil}"
                )

            # =========================
            # LOGIKA
            # =========================

            elif kategori == "logika":

                a = request.form["a"] == "True"

                b = request.form["b"] == "True"

                logika = request.form["logika"]

                if logika == "AND":

                    hasil = a and b

                elif logika == "OR":

                    hasil = a or b

                elif logika == "NOT":

                    hasil = not a

                elif logika == "XOR":

                    hasil = a ^ b

                elif logika == "NAND":

                    hasil = not (a and b)

                elif logika == "NOR":

                    hasil = not (a or b)

                riwayat.append(
                    f"Logika: {hasil}"
                )

            # =========================
            # TRANSFORMASI BILANGAN
            # =========================

            elif kategori == "transformasi":

                angka = int(
                    request.form["angka"]
                )

                biner = bin(angka)

                oktal = oct(angka)

                heksa = hex(angka)

                hasil = f"""
Biner : {biner}

Oktal : {oktal}

Hexa : {heksa}
"""

                riwayat.append(
                    f"Konversi {angka}"
                )

            # =========================
            # KONVERSI SUHU
            # =========================

            elif kategori == "suhu":

                c = float(
                    request.form["celcius"]
                )

                fahrenheit = (
                    c * 9/5
                ) + 32

                kelvin = c + 273

                reamur = c * 4/5

                hasil = f"""
Fahrenheit : {fahrenheit}

Kelvin : {kelvin}

Reamur : {reamur}
"""

                riwayat.append(
                    f"Konversi Suhu {c}"
                )

            # =========================
            # SIMPAN DATABASE
            # =========================

            cursor.execute(
                """
                INSERT INTO riwayat(hasil)
                VALUES(?)
                """,
                (str(hasil),)
            )

            conn.commit()

    except:

        hasil = "Input tidak valid"

    return render_template(
        "index.html",
        hasil=hasil,
        riwayat=riwayat
    )

# =========================
# MENJALANKAN FLASK
# =========================

if __name__ == "__main__":

    app.run(debug=True)