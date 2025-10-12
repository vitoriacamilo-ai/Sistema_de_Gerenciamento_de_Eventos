    while True:
        try:
            print(" SISTEMA DE EVENTOS ")
            print("1 - Cadastrar Evento")
            print("2 - Listar Eventos")
            print("3 - Buscar Eventos por Categoria")
            print("4 - Buscar Eventos por Data")
            print("5 - Inscrever Participante")
            print("6 - Cancelar Inscrição")
            print("7 - Check-in Participante")
            print("8 - Gerar Relatório")
            print("0 - Sair")

            opc = input("Escolha uma opção: ")

            match opc:
                case "1":
                    try:
                        tip = input("Tipo de evento (1-Workshop, 2-Palestra, 3-Evento comum): ")
                        nome = input("Nome do evento: ")
                        data = input("Data (AAAA-MM-DD): ")
                        local = input("Local: ")
                        cap = int(input("Capacidade: "))
                        cat = input("Categoria: ")
                        preco = float(input("Preço do ingresso: "))

                        if tip == "1":
                            mat = input("Material necessário: ")
                            evnt = Workshop(nome, data, local, cap, cat, preco, mat)
                        elif tip == "2":
                            pales = input("Nome do palestrante: ")
                            evnt = Palestra(nome, data, local, cap, cat, preco, pales)
                        else:
                            evnt = Evento(nome, data, local, cap, cat, preco)

                        sistema.cadastrar_evento(evnt)
                        print("Evento cadastrado com sucesso!")

                    except ValueError:
                        print("Erro: Capacidade ou preço inválido. Tente novamente.")
                    except Exception as e:
                        print(f"Erro inesperado: {e}")

                case "2":
                    print("\n=== LISTA DE EVENTOS ===")
                    for evnt in sistema.listar_eventos():
                        print(evnt)

                case "3":
                    cat = input("Informe a categoria: ")
                    resultados = sistema.buscar_por_categoria(cat)
                    print("\n=== RESULTADOS ===")
                    for evnt in resultados:
                        print(evnt)

                case "4":
                    try:
                        data = input("Informe a data (AAAA-MM-DD): ")
                        resultados = sistema.buscar_por_data(data)
                        print("\n=== RESULTADOS ===")
                        for evnt in resultados:
                            print(evnt)
                    except ValueError:
                        print("Data inválida. Use o formato AAAA-MM-DD.")

                case "5":
                    try:
                        nome = input("Nome do participante: ")
                        email = input("Email do participante: ")
                        nome_evnt = input("Nome do evento: ")
                        prt = Participante(nome, email)
                        evnt = next((e for e in sistema.eventos if e.nome == nome_evnt), None)
                        if evnt:
                            print(evnt.inscricao(prt))
                            sistema.salvar_dados()
                        else:
                            print("Evento não encontrado.")
                    except Exception as e:
                        print(f"Erro: {e}")

                case "6":
                    try:
                        email = input("Email do participante: ")
                        nome_evnt = input("Nome do evento: ")
                        evnt = next((e for e in sistema.eventos if e.nome == nome_evnt), None)
                        if evnt:
                            print(evnt.cancelar_inscricao(email))
                            sistema.salvar_dados()
                        else:
                            print("Evento não encontrado.")
                    except Exception as e:
                        print(f"Erro: {e}")

                case "7":
                    try:
                        email = input("Email do participante: ")
                        nome_evnt = input("Nome do evento: ")
                        evnt = next((e for e in sistema.eventos if e.nome == nome_evnt), None)
                        if evnt:
                            print(evnt.check_in(email))
                            sistema.salvar_dados()
                        else:
                            print("Evento não encontrado.")
                    except Exception as e:
                        print(f"Erro: {e}")

                case "8":
                    print("\n=== RELATÓRIO DE EVENTOS ===")
                    for evnt in sistema.gerar_relatorio():
                        print(evnt)

                case "0":
                    print("Saindo do sistema...")
                    break

                case _:
                    print("Opção inválida. Tente novamente.")

        except Exception as e:
            print(f"Ocorreu um erro inesperado no menu: {e}")

if __name__ == "__main__":
    menu()
