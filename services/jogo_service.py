import json
from models.jogo import Jogo

CAMINHO = "hhhh"

def salvar(lista):
    dados = []

    for jogo in lista:
        dados.append(jogo.para_dict())
    with open("jogos.json", "w",) as arquivo:
        json.dump(dados, arquivo, indent=4)
    pass

def carregar():
    jogos = []
    try:
        with open(jogos.json, "r") as arquivo:
            dados = json.load(arquivo)
            jogo = Jogo(
                dados["nome"],
                dados["genero"],
                dados["ano"]
            )
            jogos.append(jogo)
    except:
        pass
    return []
