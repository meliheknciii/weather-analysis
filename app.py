from flask import Flask, render_template
import pandas as pd
import locale 
locale.setlocale(locale.LC_TIME, "turkish")

app = Flask(__name__)

@app.route("/")
def index():
    # data
    df = pd.read_csv("hava_durumu.csv")
    df["Tarih"] = pd.to_datetime(df["Tarih"])
    # ortalama sıcaklık
    ortalama = df["Sıcaklık (°C)"].mean()
    en_sicak = df.loc[df["Sıcaklık (°C)"].idxmax()]
    en_soguk = df.loc[df["Sıcaklık (°C)"].idxmin()]
    

    return render_template("index.html",
                           ortalama = round(ortalama,2),
                           en_sicak = tuple(en_sicak),
                           en_soguk = tuple(en_soguk),
                           en_sicak_gun = en_sicak["Tarih"].day,
                           en_sicak_ay = en_sicak["Tarih"].strftime("%B"),
                           en_soguk_gun = en_soguk["Tarih"].day,
                           en_soguk_ay = en_soguk["Tarih"].strftime("%B")
                           )


if __name__ == "__main__":
    app.run(debug=True)
