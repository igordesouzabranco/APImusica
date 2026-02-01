from flask import Flask, jsonify, request

app = Flask(__name__)

musicas = [
    {
        'id': 1,
        'nome': 'Holy Mother',
        'artista': 'Starbenders'
    },
    {
        'id': 2,
        'nome': 'Mowglis Road',
        'artista': 'MARINA'
    },
    {
        'id': 3,
        'nome': 'Wannabe Gangster',
        'artista': 'Wheatus'
    }
]

#FUNCOES
#Lista todas as musicas
@app.route('/musicas', methods=['GET']) 
def obter_musicas():
    return jsonify(musicas)

#Busca musica por id
@app.route('/musicas/<int:id>', methods=['GET'])
def achar_musica_por_id(id):
    for musica in musicas:
        if musica.get('id') == id:
            return jsonify(musica)
    return None

#Busca musica por nome
@app.route('/musicas/<string:nome>', methods=['GET'])
def achar_musica_por_nome(nome):
    for musica in musicas:
        if musica.get('nome') == nome:
            return jsonify(musica)
    return None

#Busca musica por artista
@app.route('/musicas/<string:artista>', methods=['GET'])
def achar_musica_por_artista(artista):
    for musica in musicas:
        if musica.get('artista') == artista:
            return jsonify(musica)
    return None

#Edita uma musica (pelo id)
@app.route('/musicas/<int:id>', methods=['PUT'])
def editar_musica(id):
    musicaEditada = request.get_json()
    for indice, musica in enumerate(musicas):
        if musica.get('id') == id:
            musicas[indice].update(musicaEditada)
            return jsonify(musicas[indice])


#Cria uma nova musica
@app.route('/musicas', methods=['POST'])
def criar_musica():
    nova_musica = request.get_json()
    musicas.append(nova_musica)

    return jsonify(musicas)


#Deleta uma musica (pelo id)
@app.route('/musicas/<int:id>', methods=['DELETE'])
def deletar_musica(id):
    for indice, musica in enumerate(musicas):
        if musica.get('id') == id:
            del musicas[indice]
            return jsonify(musicas)



app.run(port=5000, host='localhost', debug=True)