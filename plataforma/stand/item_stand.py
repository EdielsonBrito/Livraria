from abc import ABC, abstractmethod

class ItemStand(ABC):
    """
    Classe abstrata que representa um item genérico do stand da livraria.
    Serve como base para classes específicas como Romance e Terror.
    """

    def __init__(self, nome, preco):
        self._nome = nome
        self._preco = preco

    @abstractmethod
    def aplicar_desconto(self):
      return f'{self._nome} - R${self._preco:.2f}'
    