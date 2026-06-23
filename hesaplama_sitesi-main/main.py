from flask import Flask, render_template
import os
from flask import abort
app = Flask(__name__)
@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')
@app.route('/hakkimizda/', methods=['GET', 'POST'])
def hak():
    return render_template('hak.html')
@app.route('/gizlilik-ilkeleri/', methods=['GET', 'POST'])
def gı():
    return render_template('gı.html')
@app.route('/kullanici-sozlesmesi/', methods=['GET', 'POST'])
def ks():
    return render_template('ks.html')
@app.route('/iletisim/', methods=['GET', 'POST'])
def il():
    return render_template('il.html')
@app.route('/lise-taban-puanlari/', methods=['GET', 'POST'])
def lise():
    return render_template('lise.html')
@app.route('/<il>-liseleri-taban-puanlari-ve-yuzdelik-dilimleri-lgs-meb/')
def il_sayfasi(il):
    dosya = f"{il}.html"
    print("Aranan dosya:", dosya)  # log için
    return render_template(dosya)
if __name__ == '__main__':
    app.run(debug=False)