from plataforma.stand.item_stand import ItemStand

class Romance(ItemStand):
    def __init__(self, descricao, preco):
        super().__init__(descricao, preco)

    def aplicar_desconto(self):
        # Aplica 10% de desconto no preço
        self._preco -= self._preco * 0.10  

    def __str__(self):
        return f'{self._nome} - R${self._preco:.2f}'
        