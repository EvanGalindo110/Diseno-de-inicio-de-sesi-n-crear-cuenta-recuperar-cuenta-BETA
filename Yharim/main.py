from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "clave_secreta"

@app.route('/')
def inicio():
    return render_template('inicio.html')

@app.route('/sesion')
def sesion():
    return render_template('sesion.html')

@app.route('/recuperar')
def recuperar():
    return render_template('recuperar.html')

@app.route('/listas')
def listas():
    return render_template('listas.html')

@app.route('/agregar')
def agregar():
    return render_template('agregar.html')

if __name__ == '__main__':
    app.run(debug=True)
