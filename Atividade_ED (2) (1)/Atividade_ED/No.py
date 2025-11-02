class No:
    def __init__(self, valor):
        self.proximo = None
        self.valor = valor

    def setValor(self, valor):
        self.valor = valor

    def getValor(self):
        return self.valor

    def setProximo(self, proximo):
        self.proximo = proximo

    def getProximo(self):
        return self.proximo