# ================================================================
# ARQUIVO: plataforma/livraria.py
# ================================================================

from plataforma.avaliacao import Avaliacao
from plataforma.stand.item_stand import ItemStand

class Livraria:
    # Lista que guarda todas as livrarias criadas
    livrarias = []

    def __init__(self, nome, categoria):
        # Atributos privados da classe (usam "_")
        self._nome = nome
        self._categoria = categoria
        self._ativo = True                  # Define se a livraria está ativa
        self._avaliacao = []                # Guarda avaliações feitas
        self._stand = []                    # Guarda os livros da livraria
        Livraria.livrarias.append(self)     # Adiciona esta instância à lista geral

    def __str__(self):
        # Retorna uma descrição simples da livraria
        return f'{self._nome} | {self._categoria} | {"Ativo" if self._ativo else "Inativo"}'

    @classmethod
    def listar_livrarias(cls):
        # Exibe todas as livrarias criadas até agora
        print(f'{"Nome da Livraria":<20} | {"Categoria":<15} | {"Ativo"}')
        print('-' * 60)
        for livraria in cls.livrarias:
            print(f'{livraria._nome:<20} | {livraria._categoria:<15} | {livraria.ativo}')

    @property
    def ativo(self):
        # Propriedade que retorna o status ativo/inativo de forma legível
        return 'Verdadeiro' if self._ativo else 'Falso'

    def receber_avaliacao(self, leitor, nota):
        # Cria uma nova avaliação, se a nota for válida (entre 1 e 10)
        if 0 < nota <= 10:
            avaliacao = Avaliacao(leitor, nota)
            self._avaliacao.append(avaliacao)

    def media_avaliacoes(self):
        # Calcula a média das notas recebidas
        if not self._avaliacao:
            return '_'
        soma_das_notas = sum(avaliacao._nota for avaliacao in self._avaliacao)
        quantidade = len(self._avaliacao)
        return round(soma_das_notas / quantidade, 1)

    def adicionar_no_stand(self, item):
        # Adiciona um item (livro) ao stand se for do tipo correto
        if isinstance(item, ItemStand):
            self._stand.append(item)

    def exibir_stand(self):
        # Mostra todos os livros disponíveis no stand
        print(f'Stand da Livraria {self._nome}\n')
        for i, item in enumerate(self._stand, start=1):
            print(f'{i}. {item._nome} - R${item._preco:.2f}')
