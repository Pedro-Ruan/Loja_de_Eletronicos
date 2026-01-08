print("Bem vindo ao Sistema de Estoque da ELETROTECH!\n")

produtos = {
        "mouse": {"preco": 57.90, "quantidade": 7},
        "teclado": {"preco": 100.15, "quantidade": 3},
        "carregador": {"preco": 10.00, "quantidade": 100}
    }

#While true para executar sempre que atender a condição de opções dentro do sistema
while True:
        
        #Menu do Sistema
        print("\n=== SISTEMA DE ESTOQUE - ELETROTECH ===")
        print("Funcionalidades do sistema: \n")

        print("1 - Adicionar Produto")  
        print("2 - Atualizar Produto")
        print("3 - Excluir Produto")
        print("4 - Visualizar Produtos")
        print("5 - Sair do Sistema")

        resposta = input("\nDigite o número de ação desejada: ")
        #Primeira função - Adicionar Produto
        if resposta == '1':
            print("\nEstoque atual:\n")
            for nome, info in produtos.items():
                print(f"Produto: {nome.title()} | Preço: R$ {info['preco']} | Quantidade: {info['quantidade']}\n")
                
            adicionar_produto = input("Digite o nome do produto para adicionar ao estoque: ").strip().lower()
            if adicionar_produto in produtos:
                print(f"\n{adicionar_produto.title()} já cadastrado.")
            else:
                preco = float(input("Digite o preço do produto: "))
                quantidade = int(input("Digite a quantidade em estoque: "))

                produtos[adicionar_produto] = {"preco": preco, "quantidade": quantidade}
                print(f"\nProduto {adicionar_produto.title()} adicionado com sucesso!\n")

        #Segunda função - Atualizar produto
        elif resposta == '2':
            print("\nEstoque atual: \n")
            for nome, info in produtos.items():
                print(f"Produto: {nome.title()} | Preço: R$ {info['preco']} | Quantidade: {info['quantidade']}\n")
                
            produto_atual = input("Digite o nome do produto que deseja atualizar: ").strip().lower()
            if produto_atual in produtos:
                print(f"\nProduto atual: {produto_atual.title()}")
                print(f"Preço atual: {produtos[produto_atual]['preco']}")
                print(f"Quantidade em estoque: {produtos[produto_atual]['quantidade']}\n")

                novo_nome = input("Digite o nome novo do produto (ou pressione ENTER para manter o mesmo): ").strip().lower()
                if novo_nome == "":
                    novo_nome = produto_atual

                if novo_nome != produto_atual and novo_nome in produtos:
                    print(f"\nJá existe um produto cadastrado com o nome {novo_nome.title()}. Atualização cancelada.")
                else:
                    novo_preco = float(input("Digite o novo preço do produto: "))
                    nova_quantidade = int(input("Digite a quantidade em estoque: "))
                
                    if novo_nome != produto_atual:
                        produtos[novo_nome] = produtos.pop(produto_atual)


                    produtos[novo_nome]['preco'] = novo_preco
                    produtos[novo_nome]['quantidade'] = nova_quantidade
                    
                    print(f"\nProduto {produto_atual.title()} atualizado para {novo_nome.title()}\n")
            else:
                print(f"\nProduto {produto_atual.title()} não encontrado no estoque.\n")

        #Terceira função - Excluir produto 
        elif resposta == '3':
            print("\nEstoque atual: \n")
            for nome, info in produtos.items():
                print(f"Produto: {nome.title()} | Preço: R$ {info['preco']} | Quantidade: {info['quantidade']}\n")
                
            deletar_produto = input("\nDigite o nome do produto que deseja deletar: ").strip().lower()
            if deletar_produto in produtos:
                confirmacao = input(f"\nDeseja realmente deletar {deletar_produto.title()}? [s/n]: ")
                if confirmacao.lower() == 's':
                    produtos.pop(deletar_produto)
                    print(f"\nO produto {deletar_produto.title()} foi deletado com sucesso!")
                else:
                    print("\nAção cancelada.")  
            else:
                print(f"\nProduto {deletar_produto.title()} não encontrado no estoque.\n") 

        #Quarta função - Visualizar Produtos
        elif resposta == '4':
            print("\nEstoque atual: \n")
            for nome, info in produtos.items():
                print(f"Produto: {nome.title()} | Preço: R$ {info['preco']} | Quantidade: {info['quantidade']}\n")


        #Quinta função - Sair do sistema
        elif resposta == '5':
            print("Encerrando o sistema...")
            break

        else:
            print("\nOpção inválida. Tente novamente.")

        




        


        



        

