from flask import Flask, request, jsonify


app = Flask(__name__)


tareas = [
	{"id":1, "tarea":"Aprender Flask", "completado":False},
	{"id":2, "tarea":"Practicar Flask", "completado":False},
]

@app.route("/api/tareas", methods=['GET'])
def listar_tareas():
    return jsonify(tareas)

if __name__ == '__main__':
    app.run(debug=True)