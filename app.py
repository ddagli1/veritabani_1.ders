from flask import Flask, render_template
import sqlite3

app = Flask(__name__)


@app.route("/")
def anasayfa():
    return render_template("index.html")


@app.route("/kitaplar")
def kitaplar():
    baglanti = sqlite3.connect("kutuphane.db")
    imlec = baglanti.cursor()
    imlec.execute("SELECT * FROM kitaplar")
    liste = imlec.fetchall()
    baglanti.close()

    return render_template("kitaplar.html", kitaplar=liste)


if __name__ == "__main__":
    app.run(debug=True)
