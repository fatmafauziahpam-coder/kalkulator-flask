from flask import Flask, render_template, request
import math

app = Flask(__name__)

# Menyimpan riwayat sementara
riwayat = []


@app.route("/", methods=["GET", "POST"])
def home():

    hasil = ""

    if request.method == "POST":

        kategori = request.form.get("kategori")

        try:

            # =======================
            # ARITMATIKA
            # =======================

            if kategori == "aritmatika":

                angka1 = float(request.form["angka1"])
                angka2 = float(request.form["angka2"])

                operasi = request.form["operasi"]

                if operasi == "+":
                    hasil = angka1 + angka2

                elif operasi == "-":
                    hasil = angka1 - angka2

                elif operasi == "*":
                    hasil = angka1 * angka2

                elif operasi == "/":

                    if angka2 == 0:
                        hasil = "Error: tidak bisa dibagi 0"

                    else:
                        hasil = angka1 / angka2

                elif operasi == "pangkat":
                    hasil = angka1 ** angka2

                elif operasi == "akar":

                 if angka1 < 0:
        hasil = "Error: akar negatif"

    else:
        hasil = angka1 ** 0.5


elif operasi == "modulus":

    hasil = angka1 % angka2


elif operasi == "floor":

    hasil = angka1 // angka2


                    if angka1 < 0:
                        hasil = "Error: akar negatif"

                    else:
                        hasil = math.sqrt(angka1)

                elif operasi == "modulo":
                    hasil = angka1 % angka2

                riwayat.append(
                    f"{angka1} {operasi} {angka2} = {hasil}"
                )

            # =======================
            # LOGIKA
            # =======================

            elif kategori == "logika":

                a = request.form["a"] == "True"
                b = request.form["b"] == "True"

                operasi = request.form["logika"]

                if operasi == "AND":
                    hasil = a and b

                elif operasi == "OR":
                    hasil = a or b

                elif operasi == "NOT":
                    hasil = not a

                riwayat.append(
                    f"{operasi} → {hasil}"
                )

            # =======================
            # TRANSFORMASI
            # =======================

            elif kategori == "transformasi":

                angka = int(request.form["angka"])

                biner = bin(angka)
                oktal = oct(angka)
                heksa = hex(angka)

                hasil = f'''
                Biner : {biner}
                Oktal : {oktal}
                Hexa : {heksa}
                '''

                riwayat.append(
                    f"Konversi {angka}"
                )

        except:

            hasil = "Input tidak valid"

    return render_template(
        "index.html",
        hasil=hasil,
        riwayat=riwayat
    )


if __name__ == "__main__":
    app.run(debug=True)