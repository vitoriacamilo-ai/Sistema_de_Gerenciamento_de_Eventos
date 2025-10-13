# Sistema_de_Gerenciamento_de_Eventos
Sistema de Gerenciamento de Eventos em Python, utilizando POO, herança e polimorfismo. Permite cadastrar eventos (workshops, palestras), gerenciar inscrições e check-in, emitir relatórios de inscritos, vagas e receita, com persistência de dados e testes unitários.

#  Sistema de Gerenciamento de Eventos

Projeto desenvolvido para simular o controle de **eventos**, como workshops e palestras.  
O sistema permite **cadastrar eventos**, **inscrever participantes**, **realizar check-ins**, e **salvar/carregar dados** em arquivo JSON.

---

##  Funcionalidades

- **Cadastrar Eventos**
  - Criação de **Workshops** e **Palestras**
  - Validação de data (formato `DD/MM/AAAA`)
  - Verificação de capacidade máxima
- **Listar eventos**
  - Mostra todos os eventos cadastrados com detalhes
- **Inscrever Participante**
  - Cada participante é vinculado a um evento
- **Cancelar Inscrição**
- **Realizar Check-in**
- **Buscar por Categoria ou Data**
- **Salvar e carregar dados (JSON)**

##  Classes Principais

### Evento
Classe base que representa um evento genérico.  
Possui atributos como nome, data, local, categoria, preço e capacidade.

### Workshop(Evento)
Herda de `Evento` e adiciona o atributo `material_necessario`.

### `Palestra(Evento)`
Herda de `Evento` e adiciona o atributo `palestrante`.

### `Participante`
Representa uma pessoa inscrita em um evento.  
Possui nome, e-mail e status de check-in.

### `SistemaEventos`
Gerencia todos os eventos e suas operações (cadastro, inscrição, busca, check-in, etc.).

---

##  Salvamento de Dados

Todos os eventos e participantes são armazenados no arquivo `eventos.json` de forma automática, permitindo que os dados sejam recuperados mesmo após fechar o programa.

---
## Menu principal:

--- Sistema de Gerenciamento de Eventos ---
1. Criar Workshop
2. Criar Palestra
3. Listar eventos
4. Inscrever participante
5. Cancelar inscrição
6. Check-in participante
7. Buscar por categoria
8. Buscar por data
9. Salvar dados
0. Sair




