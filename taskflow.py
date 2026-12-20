print("bem vindo ao taskflow")

lista = []

while True:
    adicionar = input("digite a task que voce deseja adicionar: ")

    lista.append(adicionar)
    continuar = input("voce deseja continuar? (s/n): ")

    if continuar.lower() == "n":
        print(lista)
        break

querremover = input("voce deseja remover algo? (s/n): ")
if querremover.lower() == "s":
    while lista:   
        remover = input("digite a task que voce deseja remover: ")
        if remover in lista:
            lista.remove(remover)
            print(lista)
        else:
            print("essa task nao ta na lista.")
            continue

        if not lista:
            print("a lista esta vazia.")
            break

        continuar2 = input("voce deseja continuar removendo? (s/n): ").strip().lower()
        if continuar2 == "n":
            print(lista)
            break
