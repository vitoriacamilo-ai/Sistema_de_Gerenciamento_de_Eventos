#projeto softex - sistema de gerenciamento de eventos
#alunos: Andrei, Luana , Vitória Camilo
#professora : Ana Carla 

# Vitória - Importa a classe date e datetime para trabalhar com datas e validações.
from datetime import date, datetime

# Vitória - Define a classe base Evento.
class Evento:
    """
    Classe base para todos os tipos de eventos.
    Implementa Encapsulamento e validações básicas.
    """
    # Vitória - Construtor da classe, usando atributos privados (Encapsulamento).
    def __init__(self, nome, data, local, capacidade_maxima, categoria, preco_ingresso):
        # Vitória - Atributos privados (__atributo) para Encapsulamento.
        self.__nome = nome
        self.__local = local
        self.__categoria = categoria
        self.__preco_ingresso = preco_ingresso
        self.__participantes = [] # Lista para armazenar objetos Participante
        self.__data = self._validar_data(data) # Validação no construtor
        self.__capacidade_maxima = self._validar_capacidade(capacidade_maxima) # Validação no construtor
    
    # --- Métodos de Validação Internos ---
    
    # Vitória - Método privado para validar se a data não é passada.
    def _validar_data(self, data_str):
        try:
            # Vitória - Converte a string de data (ex: 'dd/mm/aaaa') para um objeto date.
            data_evento = datetime.strptime(data_str, '%d/%m/%Y').date()
            # Vitória - Compara se a data do evento é anterior à data atual.
            if data_evento < date.today():
                raise ValueError("Erro: A data do evento não pode ser anterior à data atual.")
            return data_evento
        except ValueError as e:
            # Vitória - Re-lança a exceção para ser tratada externamente ou logada.
            raise ValueError(f"Erro de Data: {e}")

    # Vitória - Método privado para validar se a capacidade é um número positivo.
    def _validar_capacidade(self, capacidade):
        if not isinstance(capacidade, int) or capacidade <= 0:
            raise ValueError("Erro: A capacidade máxima deve ser um número inteiro e positivo.")
        return capacidade

    # --- Getters (Métodos para acessar atributos privados) ---

    # Vitória - Getter para o nome do evento.
    @property
    def nome(self):
        return self.__nome

    # Vitória - Getter para a data do evento (retorna um objeto date).
    @property
    def data(self):
        return self.__data

    # Vitória - Getter para o local.
    @property
    def local(self):
        return self.__local

    # Vitória - Getter para a capacidade máxima.
    @property
    def capacidade_maxima(self):
        return self.__capacidade_maxima

    # Vitória - Getter para a categoria.
    @property
    def categoria(self):
        return self.__categoria
    
    # Vitória - Getter para o preço do ingresso.
    @property
    def preco_ingresso(self):
        return self.__preco_ingresso
    
    # Vitória - Getter para a lista de participantes.
    @property
    def participantes(self):
        return self.__participantes

    # --- Setters (Métodos para modificar atributos privados com controle) ---

    # Vitória - Setter para o preço (Exemplo de controle de acesso/modificação).
    @preco_ingresso.setter
    def preco_ingresso(self, novo_preco):
        if novo_preco >= 0:
            self.__preco_ingresso = novo_preco
        else:
            raise ValueError("O preço do ingresso não pode ser negativo.")

    # --- Métodos Funcionais ---
    
    # Vitória - Método para adicionar um participante à lista (usado na Inscrição).
    def adicionar_participante(self, participante):
        # A lógica completa de "Não lotado" e "Email único" será na classe SistemaEventos.
        self.__participantes.append(participante)
    
    # Vitória - Método (Polimorfismo) para mostrar detalhes gerais. Será sobrescrito.
    def detalhes(self):
        # Retorna uma string formatada com os detalhes básicos.
        return (f"--- Detalhes do Evento ---\n"
                f"Nome: {self.__nome}\n"
                f"Data: {self.__data.strftime('%d/%m/%Y')}\n"
                f"Local: {self.__local}\n"
                f"Categoria: {self.__categoria}\n"
                f"Preço: R$ {self.__preco_ingresso:.2f}\n"
                f"Vagas: {len(self.__participantes)}/{self.__capacidade_maxima}")

# Vitória - Define a subclasse Workshop, que herda de Evento (Herança).
class Workshop(Evento):
    """
    Subclasse de Evento com atributos específicos para Workshops.
    """
    # Vitória - Construtor que chama o construtor da superclasse e adiciona material_necessario.
    def __init__(self, nome, data, local, capacidade_maxima, categoria, preco_ingresso, material_necessario):
        # Vitória - Chama o construtor da classe pai (Evento).
        super().__init__(nome, data, local, capacidade_maxima, categoria, preco_ingresso)
        # Vitória - Atributo específico do Workshop.
        self.__material_necessario = material_necessario

    # Vitória - Getter para o atributo específico.
    @property
    def material_necessario(self):
        return self.__material_necessario

    # Vitória - Sobrescrita do método detalhes (Polimorfismo).
    def detalhes(self):
        # Vitória - Chama o método da classe pai para ter os detalhes básicos.
        detalhes_base = super().detalhes()
        # Vitória - Adiciona os detalhes específicos do Workshop.
        return (f"{detalhes_base}\n"
                f"Tipo: Workshop\n"
                f"Material Necessário: {self.__material_necessario}")


# Vitória - Define a subclasse Palestra, que herda de Evento (Herança).
class Palestra(Evento):
    """
    Subclasse de Evento com atributos específicos para Palestras.
    """
    # Vitória - Construtor que chama o construtor da superclasse e adiciona palestrante.
    def __init__(self, nome, data, local, capacidade_maxima, categoria, preco_ingresso, palestrante):
        # Vitória - Chama o construtor da classe pai (Evento).
        super().__init__(nome, data, local, capacidade_maxima, categoria, preco_ingresso)
        # Vitória - Atributo específico da Palestra.
        self.__palestrante = palestrante

    # Vitória - Getter para o atributo específico.
    @property
    def palestrante(self):
        return self.__palestrante

    # Vitória - Sobrescrita do método detalhes (Polimorfismo).
    def detalhes(self):
        # Vitória - Chama o método da classe pai.
        detalhes_base = super().detalhes()
        # Vitória - Adiciona os detalhes específicos da Palestra.
        return (f"{detalhes_base}\n"
                f"Tipo: Palestra\n"
                f"Palestrante: {self.__palestrante}")

# --- Teste Rápido (Exemplo de uso) ---
if __name__ == '__main__':
    # Vitória - Cria um objeto Workshop e uma Palestra.
    try:
        workshop_git = Workshop(
            nome="Workshop de Git e GitHub",
            data="15/10/2025", # Data futura
            local="Sala 301",
            capacidade_maxima=25,
            categoria="Tech",
            preco_ingresso=50.00,
            material_necessario="Notebook e conta GitHub"
        )
        
        palestra_marketing = Palestra(
            nome="Novas Tendências de Marketing Digital",
            data="20/11/2025", # Data futura
            local="Auditório Principal",
            capacidade_maxima=150,
            categoria="Marketing",
            preco_ingresso=0.00,
            palestrante="Dr. João Silva"
        )

        print("--- Workshop Criado ---")
        # Vitória - Usa o método 'detalhes' (Polimorfismo)
        print(workshop_git.detalhes()) 
        print("\n--- Palestra Criada ---")
        # Vitória - Usa o método 'detalhes' (Polimorfismo)
        print(palestra_marketing.detalhes())
        
        # Vitória - Tentativa de criar um evento com data passada (deve falhar e ir para o except)
        evento_passado = Evento(
            nome="Teste Falho",
            data="01/01/2020", 
            local="Online",
            capacidade_maxima=10,
            categoria="Geral",
            preco_ingresso=10
        )
        
    except ValueError as e:
        print(f"\n--- Teste de Validação ---")
        print(e) # Imprime a mensagem de erro da validação de data
        
    # Vitória - Acesso a atributos via Getters (Encapsulamento)
    print(f"\nNome do Evento (Getter): {workshop_git.nome}")
    # Vitória - Modificação via Setter (Encapsulamento)
    workshop_git.preco_ingresso = 75.00
    print(f"Novo Preço (Setter): R$ {workshop_git.preco_ingresso:.2f}")
  
            