# chatbot_advocacia.py

def mostrar_boas_vindas():
    print("="*50)
    print("🧑‍⚖️  Bem-vindo ao Chatbot do Escritório de Advocacia Silva & Associados")
    print("Especializados em Direito Civil, Trabalhista, Previdenciário e Empresarial")
    print("="*50)

def menu_principal():
    print("\nComo posso te ajudar hoje?")
    print("1 - Agendar uma consulta")
    print("2 - Informações sobre áreas de atuação")
    print("3 - Falar com um atendente")
    print("4 - Encerrar atendimento")
    return input("Escolha uma opção (1-4): ")

def agendar_consulta():
    nome = input("Informe seu nome completo: ")
    email = input("Digite seu e-mail para contato: ")
    data = input("Informe a data desejada para consulta (DD/MM/AAAA): ")
    print(f"\n✅ Obrigado, {nome}! Sua solicitação de consulta para {data} foi recebida.")
    print(f"Enviaremos a confirmação para o e-mail: {email}")

def areas_de_atuacao():
    print("\n📚 Áreas de Atuação:")
    print("- Direito Civil: contratos, indenizações, família e sucessões")
    print("- Direito Trabalhista: ações contra empregador ou empregado")
    print("- Direito Previdenciário: aposentadorias, auxílios e revisões")
    print("- Direito Empresarial: contratos, societário, falências")

def falar_com_atendente():
    print("\n💬 Em breve, um atendente entrará em contato com você por e-mail ou telefone.")
    print("Horário de atendimento: Segunda a Sexta, das 09h às 17h.")

def executar_chatbot():
    mostrar_boas_vindas()
    while True:
        opcao = menu_principal()
        if opcao == "1":
            agendar_consulta()
        elif opcao == "2":
            areas_de_atuacao()
        elif opcao == "3":
            falar_com_atendente()
        elif opcao == "4":
            print("👋 Obrigado por entrar em contato. Até breve!")
            break
        else:
            print("❌ Opção inválida. Tente novamente.")

# Inicia o chatbot
if __name__ == "__main__":
    executar_chatbot()
