class TiposValidos:
    def __init__(self):
        self.valor_inteiro:int
        self.valor_float:float
        self.texto:str

    def ler_inteiro(self, mensagem) -> int:
        while True:
            try:
                valor = int(input(mensagem))

                if valor < 0:
                    print(f'O valor não pode ser negativo.')
                    continue

                return valor

            except ValueError:
                print(f'Valor inválido. Digite um valor inteiro.')

    def ler_float(self, mensagem) -> float:
        while True:
            try:
                # Trocando vírgula por ponto para aceitar valores como 10,50
                valor = float(input(mensagem).replace(',', '.'))

                if valor < 0:
                    print(f'O valor não pode ser negativo.')
                    continue

                return valor

            except ValueError:
                print(f'Valor inválido. Digite um valor numérico (ex: 10,50).')

    def ler_texto(self, mensagem) -> str:
        while True:
            texto = input(mensagem).strip()

            if texto:
                return texto
            else:
                print(f'Esse campo não pode ficar vazio.')
