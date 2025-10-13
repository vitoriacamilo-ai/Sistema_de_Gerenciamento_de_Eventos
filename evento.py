"""
-----------------------------------------------------------
SISTEMA DE GERENCIAMENTO DE EVENTOS
-----------------------------------------------------------
Descrição:
Este projeto implementa um sistema completo de gerenciamento de eventos,
permitindo o cadastro, listagem, inscrição de participantes e controle de
check-in em diferentes tipos de eventos, como palestras e workshops.

O sistema foi desenvolvido em Python com uso de classes, herança,
encapsulamento, validações e persistência de dados em formato JSON.
Além disso, inclui menus interativos e verificação de entradas do usuário.

Funcionalidades principais:
- Cadastro de eventos (Workshop e Palestra)
- Inscrição e cancelamento de participantes
- Realização de check-in
- Busca de eventos por categoria ou data
- Salvamento e carregamento automático de dados

-----------------------------------------------------------
Integrantes do projeto:
- Vitória Camilo
- Luana Feliciano
- Andrei Machado
- Juan Marcus
-----------------------------------------------------------
Estrutura do código:
1. Classe Participante
2. Classe Evento (classe base)
3. Classe Workshop (subclasse de Evento)
4. Classe Palestra (subclasse de Evento)
5. Classe SistemaEventos (gerencia todos os eventos)
6. Funções auxiliares de validação
7. Menu principal de interação com o usuário
-----------------------------------------------------------
"""

import re
import json
from datetime import date, datetime

# ----------------- PARTICIPANTE -----------------
class Participante:
    def __init__(self, nome, email, evento_inscrito=None):
        self.__nome = nome
        self.__email = email
        self.__evento_inscrito = evento_inscrito
        self.checkin = False  # Indica se o participante fez o check-in ou não

    @property
    def nome(self):
        return self.__nome

    @property
    def email(self):
        return self.__email

    @property
    def evento_inscrito(self):
        return self.__evento_inscrito

    @evento_inscrito.setter
    def evento_inscrito(self, evento):
        self.__evento_inscrito = evento

    def to_dict(self):
        return {
            "nome": self.__nome,
            "email": self.__email,
            "checkin": self.checkin
        }

    @staticmethod
    def from_dict(dados):
        p = Participante(dados["nome"], dados["email"])
        p.checkin = dados.get("checkin", False)
        return p


# ----------------- EVENTO -----------------
class Evento:
    def __init__(self, nome, data, local, capacidade_maxima, categoria, preco_ingresso):
        self.__nome = nome
        self.__local = local
        self.__categoria = categoria
        self.__preco_ingresso = preco_ingresso
        self.__participantes = []
        self.__data = self._validar_data(data)
        self.__capacidade_maxima = self._validar_capacidade(capacidade_maxima)

    def _validar_data(self, data_str):
        try:
            data_evento = datetime.strptime(data_str, '%d/%m/%Y').date()
            if data_evento < date.today():
                raise ValueError("A data do evento não pode ser anterior à data atual.")
            return data_evento
        except ValueError as e:
            raise ValueError(f"Erro de Data: {e}")

    def _validar_capacidade(self, capacidade):
        if not isinstance(capacidade, int) or capacidade <= 0:
            raise ValueError("A capacidade máxima deve ser um número inteiro e positivo.")
        return capacidade

    @property
    def nome(self):
        return self.__nome

    @property
    def data(self):
        return self.__data

    @property
    def local(self):
        return self.__local

    @property
    def capacidade_maxima(self):
        return self.__capacidade_maxima

    @property
    def categoria(self):
        return self.__categoria

    @property
    def preco_ingresso(self):
        return self.__preco_ingresso

    @preco_ingresso.setter
    def preco_ingresso(self, novo_preco):
        if novo_preco >= 0:
            self.__preco_ingresso = novo_preco
        else:
            raise ValueError("O preço do ingresso não pode ser negativo.")

    @property
    def participantes(self):
        return self.__participantes

    def detalhes(self):
        return (f"--- Detalhes do Evento ---\n"
                f"Nome: {self.__nome}\n"
                f"Data: {self.__data.strftime('%d/%m/%Y')}\n"
                f"Local: {self.__local}\n"
                f"Categoria: {self.__categoria}\n"
                f"Preço: R$ {self.__preco_ingresso:.2f}\n"
                f"Vagas: {len(self.__participantes)}/{self.__capacidade_maxima}")

    def get_nome(self):
        return self.__nome

    def get_categoria(self):
        return self.__categoria

    def get_data(self):
        return self.__data.strftime('%d/%m/%Y')

    def get_participantes(self):
        return self.__participantes

    def get_vagas_disponiveis(self):
        return self.__capacidade_maxima - len(self.__participantes)

    def adicionar_participante(self, participante):
        if len(self.__participantes) >= self.__capacidade_maxima:
            return False, "Evento lotado."
        self.__participantes.append(participante)
        participante.evento_inscrito = self
        return True, "Participante adicionado com sucesso."

    def remover_participante(self, email):
        for p in self.__participantes:
            if p.email == email:
                self.__participantes.remove(p)
                return True
        return False

    def realizar_checkin(self, email):
        for p in self.__participantes:
            if p.email == email:
                p.checkin = True
                return True
        return False

    def to_dict(self):
        return {
            "nome": self.__nome,
            "categoria": self.__categoria,
            "data": self.__data.strftime('%d/%m/%Y'),
            "local": self.__local,
            "capacidade_maxima": self.__capacidade_maxima,
            "preco_ingresso": self.__preco_ingresso,
            "participantes": [p.to_dict() for p in self.__participantes],
            "tipo": "Evento"
        }


# ----------------- WORKSHOP -----------------
class Workshop(Evento):
    def __init__(self, nome, data, local, capacidade_maxima, categoria, preco_ingresso, material_necessario):
        super().__init__(nome, data, local, capacidade_maxima, categoria, preco_ingresso)
        self.__material_necessario = material_necessario

    @property
    def material_necessario(self):
        return self.__material_necessario

    def detalhes(self):
        return f"{super().detalhes()}\nTipo: Workshop\nMaterial Necessário: {self.__material_necessario}"

    def to_dict(self):
        base = super().to_dict()
        base["tipo"] = "Workshop"
        base["material_necessario"] = self.__material_necessario
        return base


# ----------------- PALESTRA -----------------
class Palestra(Evento):
    def __init__(self, nome, data, local, capacidade_maxima, categoria, preco_ingresso, palestrante):
        super().__init__(nome, data, local, capacidade_maxima, categoria, preco_ingresso)
        self.__palestrante = palestrante

    @property
    def palestrante(self):
        return self.__palestrante

    def detalhes(self):
        return f"{super().detalhes()}\nTipo: Palestra\nPalestrante: {self.__palestrante}"

    def to_dict(self):
        base = super().to_dict()
        base["tipo"] = "Palestra"
        base["palestrante"] = self.__palestrante
        return base


# ----------------- SISTEMA -----------------
class SistemaEventos:
    def __init__(self):
        self.__eventos
