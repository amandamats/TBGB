from No import No

class Pilha:
    def __init__(self):
        self.topo = None
        self.tamanho = 0

    def __len__(self):
        return self.tamanho

    def esta_vazia(self):
        return self.tamanho == 0

    def empilhar(self, valor):
        no = No(valor)
        no.setProximo(self.topo)
        self.topo = no
        self.tamanho += 1

    def desempilhar(self):
        if self.esta_vazia():
            raise IndexError("A pilha está vazia")
        valor_removido = self.topo.getValor()
        self.topo = self.topo.getProximo()
        self.tamanho -= 1
        return valor_removido
