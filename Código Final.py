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
        # Inicializa o participante com nome, email e evento inscrito
        self.__nome = nome
        self.__email = email
        self.__evento_inscrito = evento_inscrito
        self.checkin = False  # Controle de presença (check-in)

    @property
    def nome(self):
        return self.__nome  # Retorna o nome do participante

    @property
    def email(self):
        return self.__email  # Retorna o email do participante

    @property
    def evento_inscrito(self):
        return self.__evento_inscrito  # Retorna o evento em que o participante está inscrito

    @evento_inscrito.setter
    def evento_inscrito(self, evento):
        self.__evento_inscrito = evento  # Define/atualiza o evento inscrito

    def to_dict(self):
        # Converte o participante em dicionário para salvar em JSON
        return {
            "nome": self.__nome,
            "email": self.__email,
            "checkin": self.checkin
        }

    @staticmethod
    def from_dict(dados):
        # Cria um participante a partir de um dicionário (JSON)
        p = Participante(dados["nome"], dados["email"])
        p.checkin = dados.get("checkin", False)
        return p


# ----------------- EVENTO -----------------
class Evento:
    def __init__(self, nome, data, local, capacidade_maxima, categoria, preco_ingresso):
        # Inicializa um evento com nome, data, local, capacidade, categoria e preço
        self.__nome = nome
        self.__local = local
        self.__categoria = categoria
        self.__preco_ingresso = preco_ingresso
        self.__participantes = []  # Lista para armazenar participantes
        self.__data = self._validar_data(data)  # Valida a data do evento
        self.__capacidade_maxima = self._validar_capacidade(capacidade_maxima)  # Valida capacidade

    def _validar_data(self, data_str):
        # Valida se a data do evento está no formato correto e não é anterior ao dia atual
        try:
            data_evento = datetime.strptime(data_str, '%d/%m/%Y').date()
            if data_evento < date.today():
                raise ValueError("A data do evento não pode ser anterior à data atual.")
            return data_evento
        except ValueError as e:
            raise ValueError(f"Erro de Data: {e}")

    def _validar_capacidade(self, capacidade):
        # Valida se a capacidade é um número inteiro positivo
        if not isinstance(capacidade, int) or capacidade <= 0:
            raise ValueError("A capacidade máxima deve ser um número inteiro e positivo.")
        return capacidade

    # ----------------- GETTERS E SETTERS -----------------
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

    # ----------------- MÉTODOS PRINCIPAIS -----------------
    def detalhes(self):
        # Retorna informações detalhadas do evento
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
        # Adiciona participante se ainda houver vagas
        if len(self.__participantes) >= self.__capacidade_maxima:
            return False, "Evento lotado."
        self.__participantes.append(participante)
        participante.evento_inscrito = self
        return True, "Participante adicionado com sucesso."

    def remover_participante(self, email):
        # Remove participante pelo email
        for p in self.__participantes:
            if p.email == email:
                self.__participantes.remove(p)
                return True
        return False

    def realizar_checkin(self, email):
        # Marca presença do participante
        for p in self.__participantes:
            if p.email == email:
                p.checkin = True
                return True
        return False

    def to_dict(self):
        # Converte evento em dicionário para salvar em JSON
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
        # Workshop herda de Evento e adiciona atributo material necessário
        super().__init__(nome, data, local, capacidade_maxima, categoria, preco_ingresso)
        self.__material_necessario = material_necessario

    @property
    def material_necessario(self):
        return self.__material_necessario

    def detalhes(self):
        # Sobrescreve método detalhes para incluir tipo e material
        return f"{super().detalhes()}\nTipo: Workshop\nMaterial Necessário: {self.__material_necessario}"

    def to_dict(self):
        base = super().to_dict()
        base["tipo"] = "Workshop"
        base["material_necessario"] = self.__material_necessario
        return base


# ----------------- PALESTRA -----------------
class Palestra(Evento):
    def __init__(self, nome, data, local, capacidade_maxima, categoria, preco_ingresso, palestrante):
        # Palestra herda de Evento e adiciona atributo palestrante
        super().__init__(nome, data, local, capacidade_maxima, categoria, preco_ingresso)
        self.__palestrante = palestrante

    @property
    def palestrante(self):
        return self.__palestrante

    def detalhes(self):
        # Sobrescreve método detalhes para incluir tipo e palestrante
        return f"{super().detalhes()}\nTipo: Palestra\nPalestrante: {self.__palestrante}"

    def to_dict(self):
        base = super().to_dict()
        base["tipo"] = "Palestra"
        base["palestrante"] = self.__palestrante
        return base


# ----------------- SISTEMA -----------------
class SistemaEventos:
    def __init__(self):
        self.__eventos = []  # Lista que armazena todos os eventos

    def adicionar_evento(self, evento):
        self.__eventos.append(evento)  # Adiciona um evento à lista

    def listar_eventos(self):
        # Lista todos os eventos cadastrados
        if not self.__eventos:
            print("Nenhum evento cadastrado.")
            return
        for evento in self.__eventos:
            tipo = evento.__class__.__name__
            print(f"[{tipo}]")
            print(evento.detalhes())
            print("-" * 40)

    def buscar_por_categoria(self, categoria):
        # Retorna eventos filtrados por categoria
        return [e for e in self.__eventos if e.get_categoria().lower() == categoria.lower()]

    def buscar_por_data(self, data):
        # Retorna eventos filtrados por data
        return [e for e in self.__eventos if e.get_data() == data]

    def cancelar_inscricao(self, email, nome_evento):
        # Cancela inscrição de participante
        for evento in self.__eventos:
            if evento.get_nome() == nome_evento:
                if evento.remover_participante(email):
                    print(f"Inscrição cancelada para {email}")
                    return
        print("Participante não encontrado.")

    def checkin(self, email, nome_evento):
        # Realiza check-in do participante
        for evento in self.__eventos:
            if evento.get_nome() == nome_evento:
                if evento.realizar_checkin(email):
                    print(f"{email} fez check-in.")
                    return
        print("Participante não encontrado para check-in.")

    def inscrever_participante(self, nome_evento, participante):
        # Inscreve participante em um evento
        for evento in self.__eventos:
            if evento.get_nome() == nome_evento:
                sucesso, msg = evento.adicionar_participante(participante)
                print(msg)
                return
        print("Evento não encontrado.")

    def salvar_dados(self, arquivo="eventos.json"):
        # Salva todos os eventos em JSON
        dados = [e.to_dict() for e in self.__eventos]
        with open(arquivo, "w") as f:
            json.dump(dados, f, indent=4)
        print("Dados salvos com sucesso.")

    def carregar_dados(self, arquivo="eventos.json"):
        # Carrega eventos de um arquivo JSON
        try:
            with open(arquivo, "r") as f:
                dados = json.load(f)
            for ev in dados:
                tipo = ev.get("tipo")
                if tipo == "Workshop":
                    evento = Workshop(ev["nome"], ev["data"], ev["local"],
                                      ev["capacidade_maxima"], ev["categoria"],
                                      ev["preco_ingresso"], ev["material_necessario"])
                elif tipo == "Palestra":
                    evento = Palestra(ev["nome"], ev["data"], ev["local"],
                                      ev["capacidade_maxima"], ev["categoria"],
                                      ev["preco_ingresso"], ev["palestrante"])
                else:
                    evento = Evento(ev["nome"], ev["data"], ev["local"],
                                    ev["capacidade_maxima"], ev["categoria"],
                                    ev["preco_ingresso"])
                for p in ev.get("participantes", []):
                    evento.adicionar_participante(Participante.from_dict(p))
                self.adicionar_evento(evento)
            print("Eventos carregados com sucesso!")
        except FileNotFoundError:
            print("Nenhum arquivo de dados encontrado.")


# ----------------- FUNÇÕES DE VALIDAÇÃO -----------------
def validar_data():
    while True:
        data_str = input("Data (dd/mm/yyyy): ")
        if not re.match(r"^\d{2}/\d{2}/\d{4}$", data_str):
            print(" Formato inválido. Use DD/MM/AAAA.")
            continue
        try:
            data = datetime.strptime(data_str, "%d/%m/%Y").date()
            if data < date.today():
                print(" A data não pode ser anterior a hoje.")
                continue
            return data_str
        except ValueError:
            print(" Data inválida. Tente novamente.")


def validar_inteiro(mensagem):
    while True:
        valor = input(mensagem)
        if not valor.isdigit():
            print(" Digite apenas números inteiros.")
            continue
        valor = int(valor)
        if valor <= 0:
            print(" O número deve ser positivo.")
            continue
        return valor


def validar_preco(mensagem):
    while True:
        valor = input(mensagem)
        try:
            preco = float(valor)
            if preco < 0:
                print(" O preço não pode ser negativo.")
                continue
            return preco
        except ValueError:
            print(" Digite um valor numérico válido (ex: 20.50).")


# ----------------- MENU -----------------
def menu():  # Função Menu principal do sistema
    sistema = SistemaEventos()  # Instancia o sistema
    sistema.carregar_dados()  # Carrega dados previamente salvos

    while True:
        print("\n--- Sistema de Gerenciamento de Eventos ---")
        print("1. Criar Workshop")
        print("2. Criar Palestra")
        print("3. Listar eventos")
        print("4. Inscrever participante")
        print("5. Cancelar inscrição")
        print("6. Check-in participante")
        print("7. Buscar por categoria")
        print("8. Buscar por data")
        print("9. Salvar dados")
        print("0. Sair")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            try:
                nome = input("Nome do Workshop: ")
                data = validar_data()
                local = input("Local: ")
                capacidade = validar_inteiro("Capacidade máxima: ")
                categoria = input("Categoria: ")
                preco = validar_preco("Preço ingresso: ")
                material = input("Material necessário: ")
                evento = Workshop(nome, data, local, capacidade, categoria, preco, material)
                sistema.adicionar_evento(evento)
                print(" Workshop criado com sucesso!")
            except Exception as e:
                print(f"Erro: {e}")

        elif escolha == "2":
            try:
                nome = input("Nome da Palestra: ")
                data = validar_data()
                local = input("Local: ")
                capacidade = validar_inteiro("Capacidade máxima: ")
                categoria = input("Categoria: ")
                preco = validar_preco("Preço ingresso: ")
                palestrante = input("Palestrante: ")
                evento = Palestra(nome, data, local, capacidade, categoria, preco, palestrante)
                sistema.adicionar_evento(evento)
                print(" Palestra criada com sucesso!")
            except Exception as e:
                print(f"Erro: {e}")

        elif escolha == "3":
            sistema.listar_eventos()

        elif escolha == "4":
            nome_evento = input("Nome do evento: ")
            nome_part = input("Nome do participante: ")
            email_part = input("Email do participante: ")
            participante = Participante(nome_part, email_part)
            sistema.inscrever_participante(nome_evento, participante)

        elif escolha == "5":
            nome_evento = input("Nome do evento: ")
            email_part = input("Email do participante: ")
            sistema.cancelar_inscricao(email_part, nome_evento)

        elif escolha == "6":
            nome_evento = input("Nome do evento: ")
            email_part = input("Email do participante: ")
            sistema.checkin(email_part, nome_evento)

        elif escolha == "7":
            categoria = input("Categoria: ")
            encontrados = sistema.buscar_por_categoria(categoria)
            if not encontrados:
                print("Nenhum evento encontrado nessa categoria.")
            for e in encontrados:
                print(e.detalhes())
                print("-" * 40)

        elif escolha == "8":
            data = validar_data()
            encontrados = sistema.buscar_por_data(data)
            if not encontrados:
                print("Nenhum evento encontrado nessa data.")
            for e in encontrados:
                print(e.detalhes())
                print("-" * 40)

        elif escolha == "9":
            sistema.salvar_dados()

        elif escolha == "0":
            print("Saindo...")
            break
        else:
            print(" Opção inválida!")


# ----------------- PONTO DE ENTRADA -----------------
if __name__ == "__main__":
    menu()  # Executa o menu principal

