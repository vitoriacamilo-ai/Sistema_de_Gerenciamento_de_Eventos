# --------------------- SISTEMA DE GERENCIAMENTO ------------------------

# Classe principal que gerencia todos os eventos
class SistemaEventos:
    def __init__(self):
        self.__eventos = []

    # Adiciona um novo evento ao sistema
    def adicionar_evento(self, evento):
        self.__eventos.append(evento)

    # Lista todos os eventos cadastrados
    def listar_eventos(self):
        for evento in self.__eventos:
            print(evento.detalhes())

    # Busca eventos por categoria (case-insensitive)
    def buscar_por_categoria(self, categoria):
        encontrados = [e for e in self.__eventos if e.get_categoria().lower() == categoria.lower()]
        return encontrados

    # Busca eventos por data (string)
    def buscar_por_data(self, data):
        encontrados = [e for e in self.__eventos if e.get_data() == data]
        return encontrados

    # Cancela inscrição de participante pelo e-mail e nome do evento
    def cancelar_inscricao(self, email, nome_evento):
        for evento in self.__eventos:
            if evento.get_nome() == nome_evento:
                if evento.remover_participante(email):
                    print(f"Inscrição cancelada para {email}")
                    return
        print("Participante não encontrado.")

    # Marca check-in do participante em um evento
    def checkin(self, email, nome_evento):
        for evento in self.__eventos:
            if evento.get_nome() == nome_evento:
                if evento.realizar_checkin(email):
                    print(f"{email} fez check-in.")
                    return
        print("Participante não encontrado para check-in.")

    # Realiza inscrição em evento com todas as regras de validação
    def inscrever_participante(self, nome_evento, participante):
        for evento in self.__eventos:
            if evento.get_nome() == nome_evento:
                sucesso, msg = evento.adicionar_participante(participante)
                print(msg)
                return
        print("Evento não encontrado.")

    # Salva todos os dados dos eventos e participantes
    def salvar_dados(self):
        dados = []
        for evento in self.__eventos:
            tipo = "Workshop" if isinstance(evento, Workshop) else "Palestra"
            participantes = [p.to_dict() for p in evento.get_participantes()]
            dados.append({
                "nome": evento.get_nome(),
                "categoria": evento.get_categoria(),
                "data": evento.get_data(),
                "local": evento.get_local(),
                "vagas": evento.get_vagas_disponiveis() + len(participantes),
                "tipo": tipo,
                "participantes": participantes
            })
         # Grava os dados no arquivo eventos.json
        with open("eventos.json", "w") as f:
            json.dump(dados, f, indent=4)
        print("Dados salvos com sucesso.")
        
