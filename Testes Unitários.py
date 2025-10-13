import unittest
from datetime import date, timedelta
from main import Participante, Evento, Workshop, Palestra, SistemaEventos

class TestSistemaEventos(unittest.TestCase):

    def setUp(self):
        # Data futura válida
        self.data_futura = (date.today() + timedelta(days=10)).strftime("%d/%m/%Y")
        # Instâncias base
        self.participante = Participante("Andrei", "andrei@email.com")
        self.evento = Evento("Evento Teste", self.data_futura, "Recife", 2, "Tech", 50.0)
        self.workshop = Workshop("Workshop Python", self.data_futura, "Online", 5, "Programação", 100.0, "Notebook")
        self.palestra = Palestra("Palestra IA", self.data_futura, "Softex", 10, "Inovação", 0.0, "Dr. Smith")
        self.sistema = SistemaEventos()

    #  Testa criação de participante
    def test_criacao_participante(self):
        self.assertEqual(self.participante.nome, "Andrei")
        self.assertFalse(self.participante.checkin)

    #  Testa validação de capacidade do evento
    def test_capacidade_invalida(self):
        with self.assertRaises(ValueError):
            Evento("Erro Capacidade", self.data_futura, "Recife", 0, "Tech", 10)

    #  Testa adicionar participante ao evento
    def test_adicionar_participante(self):
        sucesso, msg = self.evento.adicionar_participante(self.participante)
        self.assertTrue(sucesso)
        self.assertIn("sucesso", msg)
        self.assertEqual(len(self.evento.participantes), 1)

    #  Testa evento lotado
    def test_evento_lotado(self):
        p1 = Participante("Luana", "luana@email.com")
        p2 = Participante("Vitória", "vitoria@email.com")
        self.evento.adicionar_participante(p1)
        self.evento.adicionar_participante(p2)
        p3 = Participante("Juan", "juan@email.com")
        sucesso, msg = self.evento.adicionar_participante(p3)
        self.assertFalse(sucesso)
        self.assertEqual(msg, "Evento lotado.")

    #  Testa check-in do participante
    def test_checkin_participante(self):
        self.evento.adicionar_participante(self.participante)
        self.evento.realizar_checkin("andrei@email.com")
        self.assertTrue(self.participante.checkin)

    #  Testa detalhes do workshop
    def test_detalhes_workshop(self):
        detalhes = self.workshop.detalhes()
        self.assertIn("Workshop", detalhes)
        self.assertIn("Material Necessário", detalhes)

    #  Testa detalhes da palestra
    def test_detalhes_palestra(self):
        detalhes = self.palestra.detalhes()
        self.assertIn("Palestra", detalhes)
        self.assertIn("Palestrante", detalhes)

    #  Testa busca por categoria no sistema
    def test_buscar_categoria(self):
        self.sistema.adicionar_evento(self.workshop)
        encontrados = self.sistema.buscar_por_categoria("programação")
        self.assertEqual(len(encontrados), 1)
        self.assertIsInstance(encontrados[0], Workshop)

    #  Testa cancelamento de inscrição
    def test_cancelar_inscricao(self):
        self.evento.adicionar_participante(self.participante)
        self.sistema.adicionar_evento(self.evento)
        self.sistema.cancelar_inscricao(self.participante.email, "Evento Teste")
        self.assertEqual(len(self.evento.participantes), 0)

    #  Testa salvar e carregar dados
    def test_salvar_e_carregar_dados(self):
        self.sistema.adicionar_evento(self.workshop)
        self.sistema.salvar_dados("teste_eventos.json")

        novo_sistema = SistemaEventos()
        novo_sistema.carregar_dados("teste_eventos.json")

        self.assertEqual(len(novo_sistema.buscar_por_categoria("programação")), 1)

if __name__ == "__main__":
    unittest.main()
