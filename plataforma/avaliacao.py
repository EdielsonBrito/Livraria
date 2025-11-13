from abc import ABC, abstractmethod

class Avaliacao:
    def __init__(self, leitor, nota):
        self._leitor = leitor
        self._nota = nota

    @property
    def leitor(self):
        return self._leitor

    @property
    def nota(self):
        return self._nota

    def __str__(self):
        return f'{self._leitor} avaliou com nota {self._nota}'