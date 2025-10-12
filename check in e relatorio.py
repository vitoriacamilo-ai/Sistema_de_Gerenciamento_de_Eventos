class SistemaEventos:
    def __init__(self):
        self.eventos = []#Lista dos eventos
        self.participantes = []# Lista dos participantes

#Parte do check 
    def checkin_participante(self, email, nome_evento): 
        for ppt in self.participantes:
            if ppt.get_email() == email and ppt.get_evento() == nome_evento:#Procurando o participante
                ppt.set_presenca(True)#Achou
                return True#Ai retorna true, caso não ache(Erro)
        return False#Ai retorna essa bomba(False)

#Parte do relatório 
    def total_inscritos_evento(self, nome_evento):
        return sum(1 for ppl in self.participantes if ppl.get_evento() == nome_evento)#Basicamente conta quantas pessoas tem no evento que a gente escolher

    def eventos_com_vagas(self):
        return [e.get_nome() for e in self.eventos if self.total_inscritos_evento(e.get_nome()) < e.get_capacidade()]#Essa parte eu fiz com gpt, mas é basicamente um retorno da lista com os nomes dos eventos que não estão lotados, pra ver qual ainda tem vaga. esse código ta limpo e horrivel ao msm tempo

    def receita_evento(self, nome_evento):
        for e in self.eventos:
            if e.get_nome() == nome_evento:
                return self.total_inscritos_evento(nome_evento) * e.get_preco()#Aqui é o calculo da receita ele calcula participantes x valor do coisa, ingresso, ticket, qualquer q seja o nome que a gente va colocar
        return 0 #Caso o evento n existir, retorna 0

class Participante:#Participante(Fiz pq meio q eu precisava dessa parte, ai dps compara com o de Luana e ve qual ficou melhorzinho, não q va mudar muita coisa)
    def __init__(self, nome, email, evento):
        self.__nome = nome
        self.__email = email
        self.__evento = evento
        self.__presenca = False #Aqui é onde funciona o check, false pq so vira true quando alguem de fato marcar presença, no caso fazer o check

    def get_email(self):
        return self.__email

    def get_evento(self):
        return self.__evento

    def get_presenca(self):
        return self.__presenca

    def set_presenca(self, status):
        self.__presenca = status
      



