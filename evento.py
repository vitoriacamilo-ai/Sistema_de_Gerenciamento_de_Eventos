#projeto softex - sistema de gerenciamento de eventos
#alunos: Andrei, Luana , Vitória Camilo
#professora : ana carla 


class evento:
    def __init__(self, nome, data, local, capacidade):
        self.nome = nome
        self.data = data
        self.local = local
        self.capacidade = capacidade
        self.participantes = []

    def adicionar_participante(self, participante):
        if len(self.participantes) < self.capacidade:
            self.participantes.append(participante)
            return True
        else: 
            return False

    def remover_participante(self, participante):
        if participante in self.participantes:
            self.participantes.remove(participante)
            return True
        else:
            return False

    def listar_participantes(self):
        return self.participantes

    def detalhes_evento(self):
        return {
            "nome": self.nome,
            "data": self.data,
            "local": self.local,
            "capacidade": self.capacidade,
            "participantes": len(self.participantes)
        }

#criar subclasse workshop e palestra (polimorfimo + atributos extras)
class Workshop(evento):
    def __init__(self, nome, data, local, capacidade, tema, duracao):
        super().__init__(nome, data, local, capacidade)
        self.tema = tema
        self.duracao = duracao
    def __init__(self, nome, data, local, capacidade, duracao, instrutor):
        super().__init__(nome, data, local, capacidade)
        self.duracao = duracao
        self.instrutor = instrutor

    def detalhes_evento(self):
        detalhes = super().detalhes_evento()
        detalhes.update({
            "duracao": self.duracao,
            "instrutor": self.instrutor
        })
        return detalhes
class Palestra(evento):
    def __init__(self, nome, data, local, capacidade, tema, duracao):
        super().__init__(nome, data, local, capacidade)
        self.tema = tema
        self.duracao = duracao

    def detalhes_evento(self):
        detalhes = super().detalhes_evento()
        detalhes.update({
            "tema": self.tema,
            "duracao": self.duracao
        })
        return detalhes
    #exceções para capacidade excedida e participante não encontrado
    class CapacidadeExcedidaError(Exception):   
        pass
    class ParticipanteNaoEncontradoError(Exception):
        pass
    #métodos para salvar e carregar eventos de um arquivo (persistência de dados)
    import json
    def salvar_evento(self, filename):
        with open(filename, 'w') as f:
            fson.dump(self.detalhes_eventos(),f)
            