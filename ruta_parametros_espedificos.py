from flask import Flask

app = Flask(__name__)

@app.route("/cadena/<string:nombre>")
def demo_cadena(nombre:str):
    return f"String: {nombre} -> Tipo de Dato: {type(nombre).__name__}"


@app.route("/entero/<int:numero>")
def demo_entero(numero:int):
    return f"Entero: {numero} -> Tipo de Dato: {type(numero).__name__}"

@app.route("/decimal/<float:decimal>")
def demo_decimal(decimal:float):
    return f"Decimal: {decimal} -> Tipo de Dato: {type(decimal).__name__}"

@app.route("/ruta/<path:ruta>")
def demo_ruta(ruta):
    return f"Ruta: {ruta}"

if __name__=="__main__":
    app.run(debug=True)