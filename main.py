from flask import Flask, render_template, request

app = Flask(__name__)

tarefas = [
    {
        "id": 1,
        "label": "Armadura de couro",
        "finished": True
    },
    {
        "id": 2,
        "label": "Adaga do lorde",
        "finished": True   
    }
]

@app.route("/", methods=["GET", "POST"])
def render_tarefas():
    print(request.method)

    if request.method == "POST":
        name = request.form["name"]
        id = tarefas[-1]["id"] + 1
        tarefas.append({
            "id": id,
            "label": name,
            "finished": True
        })
        
    return render_template("index.html", tarefas = tarefas)
 
Personagens = [
{
    "id": 1,
    "name" : "Lucky",
    "class" : "Ladino",
    "race": "Halfling",
    "nickname": "Morte branca"
},
{
    "id": 2,
    "name" : "Netuno",
    "class" : "Mago",
    "race": "Etergenito",
    "nickname": "O eterno aprendiz"
},
{
    "id": 3,
    "name" : "Trezius",
    "class" : "Artifice",
    "race": "Humano",
    "nickname": "O inventor"
},
{
    "id": 4,
    "name" : "Hazard",
    "class" : "Paladino",
    "race": "Draconato",
    "nickname": "Enviado da guerra"
}
]

@app.route("/Personagem/<perso_id>")
def render_person(perso_id):
    Personagem_encontrado = None

    for Personagem in Personagens:
        if Personagem["id"] == int(perso_id):
            Personagem_encontrado = Personagem
            break
    if Personagem_encontrado is None:
        return render_template("personagem_nao_encontrado.html")
    
    return render_template("Personagens.html", Personagem = Personagem_encontrado)



@app.route("/Personagem", methods=["GET", "POST"])
def render_party():
    print(request.method)

    if request.method == "POST":
        name = request.form["name"]

        if len(name) == 0:
            return render_template("party.html", party=Personagens, erro = "Nome é obrigatório")

        id = Personagens[-1]["id"] + 1
        classe = request.form["class"]
        race = request.form["race"]
        nickname = request.form["nickname"]

        Personagens.append({
            "id": id,
            "name": name,
            "class": classe,
            "race": race,
            "nickname": nickname
        })
    return render_template('party.html', party=Personagens)


app.run(debug=True)