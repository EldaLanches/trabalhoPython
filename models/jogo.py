class Jogo:
    def __init__(self, nome, genero, ano):
        self.nome = nome
        self.genero = genero
        self.ano = ano

    def exibir(self):
        print(f"{self.nome} - {self.genero} ({self.ano})")

    def para_dict(self):
        return {
            "titulo": self.__titulo,
            "autor": self.__genero,
            "ano": self.__ano,
        }

    @staticmethod
    def de_dict(dados):
            return Jogo(
                dados["nome"],
                dados["genero"],
                dados["ano"]
            )
        pass
