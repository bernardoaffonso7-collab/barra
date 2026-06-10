# Etapa 1: Recepção do Cliente - Cardápio
def mostrar_cardapio():
    cardapio = {
        "sushi": 25.0,
        "sashimi": 30.0,
        "tempura": 20.0,
        "yakisoba": 28.0,
        "missoshiro": 10.0
    }
    print("\n" + "="*40)
    print("   Restaurante Tanoshimi - Cardápio")
    print("="*40)
    for item, preco in cardapio.items():
        print(f"  {item.capitalize():15} R$ {preco:>6.2f}")
    print("="*40)
    return cardapio

# Etapa 2: Fazer Pedido
def fazer_pedido(cardapio):
    pedido = {}
    print("\n🍣 Faça seu pedido 🍜")
    print("Digite o nome do item e a quantidade (ou 'sair' para finalizar)")
    
    while True:
        print("\nItens disponíveis:", ", ".join(cardapio.keys()))
        item = input("Item: ").lower().strip()
        
        if item == 'sair':
            break
        
        # Verifica se o item existe no cardápio
        if item in cardapio:
            try:
                quantidade = int(input(f"Quantidade de {item}: "))
                if quantidade > 0:
                    if item in pedido:
                        pedido[item] += quantidade
                    else:
                        pedido[item] = quantidade
                    print(f"✅ {quantidade}x {item} adicionado ao pedido!")
                else:
                    print("❌ Quantidade deve ser maior que zero!")
            except ValueError:
                print("❌ Por favor, digite um número válido!")
        else:
            print(f"❌ '{item}' não está no cardápio! Escolha um item válido.")
    
    return pedido

# Etapa 3: Visualizar Pedido Atual
def visualizar_pedido(pedido, cardapio):
    if not pedido:
        print("\n📋 Seu pedido está vazio!")
        return 0
    
    print("\n" + "="*50)
    print("              SEU PEDIDO ATUAL")
    print("="*50)
    print(f"{'Item':<15} {'Qtd':<5} {'Preço Unit.':<12} {'Subtotal':<10}")
    print("-"*50)
    
    total = 0
    for item, quantidade in pedido.items():
        preco_unitario = cardapio[item]
        subtotal = preco_unitario * quantidade
        total += subtotal
        print(f"{item.capitalize():<15} {quantidade:<5} R$ {preco_unitario:>6.2f}     R$ {subtotal:>7.2f}")
    
    print("-"*50)
    print(f"{'TOTAL DO PEDIDO:':<40} R$ {total:>7.2f}")
    print("="*50)
    return total

# Etapa 4: Modificar Pedido
def modificar_pedido(pedido, cardapio):
    if not pedido:
        print("📋 Pedido vazio! Faça um pedido primeiro.")
        return pedido
    
    print("\n✏️ Modificando Pedido")
    print("Opções:")
    print("1 - Adicionar mais itens")
    print("2 - Remover itens")
    print("3 - Alterar quantidade")
    print("4 - Voltar ao menu principal")
    
    opcao = input("\nEscolha uma opção (1-4): ")
    
    if opcao == '1':
        # Adicionar mais itens
        novos_itens = fazer_pedido(cardapio)
        for item, qtd in novos_itens.items():
            if item in pedido:
                pedido[item] += qtd
            else:
                pedido[item] = qtd
        print("✅ Pedido atualizado!")
    
    elif opcao == '2':
        # Remover itens
        print("\nItens no pedido:", ", ".join(pedido.keys()))
        item_remover = input("Digite o nome do item para remover: ").lower().strip()
        if item_remover in pedido:
            del pedido[item_remover]
            print(f"✅ {item_remover} removido do pedido!")
        else:
            print(f"❌ {item_remover} não está no pedido!")
    
    elif opcao == '3':
        # Alterar quantidade
        print("\nItens no pedido:", ", ".join(pedido.keys()))
        item_alterar = input("Digite o nome do item: ").lower().strip()
        if item_alterar in pedido:
            try:
                nova_qtd = int(input(f"Nova quantidade para {item_alterar}: "))
                if nova_qtd > 0:
                    pedido[item_alterar] = nova_qtd
                    print(f"✅ Quantidade de {item_alterar} alterada para {nova_qtd}!")
                elif nova_qtd == 0:
                    del pedido[item_alterar]
                    print(f"✅ {item_alterar} removido do pedido (quantidade zero)!")
                else:
                    print("❌ Quantidade deve ser positiva!")
            except ValueError:
                print("❌ Digite um número válido!")
        else:
            print(f"❌ {item_alterar} não está no pedido!")
    
    elif opcao == '4':
        print("↩️ Voltando ao menu principal...")
    
    else:
        print("❌ Opção inválida!")
    
    return pedido

# Etapa 5: Sistema Principal
def sistema_restaurante():
    print("🎌 Bem-vindo ao Restaurante Tanoshimi! 🎌")
    
    # Mostrar cardápio
    cardapio = mostrar_cardapio()
    
    pedido = {}
    
    while True:
        print("\n" + "="*40)
        print("            MENU PRINCIPAL")
        print("="*40)
        print("1 - Fazer pedido")
        print("2 - Visualizar pedido")
        print("3 - Modificar pedido")
        print("4 - Finalizar pedido e pagar")
        print("5 - Sair")
        print("="*40)
        
        opcao = input("Escolha uma opção (1-5): ")
        
        if opcao == '1':
            pedido = fazer_pedido(cardapio)
        elif opcao == '2':
            visualizar_pedido(pedido, cardapio)
        elif opcao == '3':
            pedido = modificar_pedido(pedido, cardapio)
        elif opcao == '4':
            if pedido:
                total = visualizar_pedido(pedido, cardapio)
                
                # Perguntar sobre taxa de serviço
                print("\n💳 Finalizando compra")
                taxa_servico = input("Deseja incluir taxa de serviço (10%)? (s/n): ").lower()
                if taxa_servico == 's':
                    total_com_taxa = total * 1.10
                    print(f"Taxa de serviço (10%): R$ {total * 0.10:.2f}")
                    print(f"💰 TOTAL A PAGAR: R$ {total_com_taxa:.2f}")
                else:
                    print(f"💰 TOTAL A PAGAR: R$ {total:.2f}")
                
                print("\n🍜 Obrigado pela preferência! Volte sempre! 🍣")
                break
            else:
                print("📋 Você ainda não fez nenhum pedido!")
        elif opcao == '5':
            print("👋 Até logo! Obrigado pela visita!")
            break
        else:
            print("❌ Opção inválida! Tente novamente.")

# Executar o sistema
if __name__ == "__main__":
    sistema_restaurante()