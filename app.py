from flask import Flask, render_template, request
# from datetime import datetime #debug.log'am 
# debug log pats taisās

app = Flask(__name__) 

@app.route('/')
def index():
    return render_template('istaba.html', result=None)

@app.route('/exit', methods=['GET', 'POST'])
def exit():
    result = None       # ŠEIT TAS JOKS AR NONE NAV LABA PAROLE IR SPECIĀLI!
    if request.method == 'POST':
        password = request.form.get('password')
        if password == "2105":
            result = f"{password} ir pareiza parole!"
        else: result = f"'{password}' nav laba parole. Ievadiet paroli."
    return render_template('modernais_hello.html', result=result)   


@app.route("/mantas/soma", methods=["POST"])
def mantas_soma():
    return render_template("istaba.html", lietasNosaukums="Soma. Iekšā zīmīte: 'LPP SK + 2 PED C'. Otrā pusē: 'NULL FUENF'")

@app.route("/mantas/zurnals", methods=["POST"])
def mantas_zurnals():
    return render_template("istaba.html", lietasNosaukums="Žurnāls: PLACE MAGAZINE '26, 21 lpp, ISSN 2763-5305")

@app.route("/mantas/tomats", methods=["POST"])
def mantas_tomats():
    return render_template("istaba.html", lietasNosaukums="tas... ir tomāts. Milzīgs gan. No diviem pēdējiem šogad... hey, divi pēdējie! Un tur ir divnieks! Divreiz divi cipari?")

if __name__ == '__main__':
    app.run(debug=True)         # lai varētu palaist
 
