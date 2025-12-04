from flask import Flask, render_template
import os

app = Flask("Cancha Oso Negro")

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/servicios')
def servicios():
    return render_template("servicios.html")

@app.route('/reservas')
def reservas():
    return render_template("reservas.html")

@app.route('/contacto')
def contacto():
    return render_template("contacto.html")

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
