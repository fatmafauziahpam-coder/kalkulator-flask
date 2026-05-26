from flask import Flask, render_template, request
import sqlite3
import math

app = Flask(__name__)

# ======================
# DATABASE
# ======================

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

riwayat = []

# ======================
# HOME
# ======================

@app.route("/", methods=["GET", "POST"])
def home():

    hasil = ""

    try:

        if request.method == "POST":

            kategori = request.form["kategori"]

            # ======================
            # ARITMATIKA
            # ======================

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

            # ======================
            # LOGIKA
            # ======================

            elif kategori == "logika":

                a = (
                    request.form["a"]
                    == "True"
                )

                b = (
                    request.form["b"]
                    == "True"
                )

                operasi = request.form["logika"]

                if operasi == "AND":
                    hasil = a and b

                elif operasi == "OR":
                    hasil = a or b

                elif operasi == "NOT":
                    hasil = not a

                elif operasi == "XOR":
                    hasil = a ^ b

                elif operasi == "NAND":
                    hasil = not (a and b)

                elif operasi == "NOR":
                    hasil = not (a or b)

                riwayat.append(
                    f"Logika: {hasil}"
                )

            # ======================
            # TRANSFORMASI
            # ======================

            elif kategori == "transformasi":

                angka = int(
                    request.form["angka"]
                )

                hasil = f"""
Biner : {bin(angka)}

Oktal : {oct(angka)}

Hexa : {hex(angka)}
"""

                riwayat.append(
                    f"Transformasi {angka}"
                )

            # ======================
            # SUHU
            # ======================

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
                    f"Suhu {c}"
                )

            # ======================
            # MATA UANG
            # ======================

            elif kategori == "matauang":

                rupiah = float(
                    request.form["rupiah"]
                )

                tujuan = request.form["tujuan"]

                if tujuan == "usd":
                    hasil = (
                        f"USD : {rupiah / 16000}"
                    )

                elif tujuan == "eur":
                    hasil = (
                        f"EUR : {rupiah / 17000}"
                    )

                elif tujuan == "sgd":
                    hasil = (
                        f"SGD : {rupiah / 12000}"
                    )

                elif tujuan == "yen":
                    hasil = (
                        f"YEN : {rupiah / 110}"
                    )

                riwayat.append(
                    f"Mata Uang {rupiah}"
                )

            # ======================
            # FAKTORIAL
            # ======================

            elif kategori == "faktorial":

                angka = int(
                    request.form["angka"]
                )

                hasil = math.factorial(
                    angka
                )

                riwayat.append(
                    f"Faktorial {angka}"
                )

            # ======================
            # FIBONACCI
            # ======================

            elif kategori == "fibonacci":

                n = int(
                    request.form["angka"]
                )

                a = 0
                b = 1

                fibo = []

                for i in range(n):

                    fibo.append(a)

                    c = a + b

                    a = b
                    b = c

                hasil = fibo

                riwayat.append(
                    f"Fibonacci {n}"
                )

            # ======================
            # DATABASE
            # ======================

            cursor.execute(
                """
                INSERT INTO riwayat(hasil)
                VALUES(?)
                """,
                (str(hasil),)
            )

            conn.commit()

    except Exception as e:

        hasil = str(e)

        hasil = "Input tidak valid"

    return render_template(
        "index.html",
        hasil=hasil,
        riwayat=riwayat
    )

# ======================
# RUN FLASK
# ======================

if __name__ == "__main__":

    app.run(debug=True)