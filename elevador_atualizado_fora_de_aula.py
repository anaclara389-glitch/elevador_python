import time
andar_atual = 0
andar_destino = 0
andar_maximo = 5
andar_minimo = 0
porta_aberta = False

while True:
    print(f"elevador no andar {andar_atual}")
    andar_destino = int(input("Digite o andar desejado (de 0 até 5) ou -1 para sair: "))

    if andar_destino == -1:
        print("Saindo do elevador...")
        time.sleep(1)
        
        break
    if andar_destino < 0 or andar_destino > 5:
        print("\033[31mAndar inválido! Tente novamente\033[m")

    else:
        while andar_atual != andar_destino:

            if andar_destino > andar_atual:
                
                print(F"Subindo...\nPassando pelo andar {andar_atual}")
                time.sleep(1)

                andar_atual += 1

            elif andar_destino < andar_atual:
                print("Descendo...")
                time.sleep(1)

                andar_atual -= 1

            print(15 * "-")

        print(f"Chegamos ao andar: {andar_atual}")

        print(f"Abrndo as portas no andar {andar_atual}")
        time.sleep(0.5)

        print("Portas abertas")
        portas_abertas = True
        time.sleep(0.5)
        print(15 * "-")

        print("Fechando portas")
        portas_abertas = False
        time.sleep(0.5)

    print("Elevador desligando")
    time.sleep(1)
    print(15 * "-")
        