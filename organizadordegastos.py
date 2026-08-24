nomes = []
valores = []
while True:
  print(" 1 - Adicionar dispesas")
  print(" 2 - Ver gastos cadastrados e total")
  print(" 3 - Sair")

  opcao = input("Escolha uma opção:")
  if opcao == "1":
    nome = input("O que você comprou?:")
    valor = float(input("Quanto custou:"))

    nomes.append(nome)
    valores.append(valor)

    print(f"'{nome}' registrado")

  elif opcao == "2":
    if len(nomes) == 0:
      print("Nenhum gasto registrado")
    else:
      print(" --Seus Gastos-- ")
      for i in range(len(nomes)):
        print(f"{nomes[i]}: R${valores[i]:.2f}")
      print(f"Total gasto: R${sum(valores):.2f}")

  elif opcao == "3":
    print("Saindo do Programa")
    break
  else:
    print("Opção inválida! Tente novamente.")
