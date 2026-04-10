import threading
import random
import time

DISTANCIA = 50

# Lock para proteger o acesso à variável compartilhada 'vencedor'
lock = threading.Lock()

# Event para sinalizar que a corrida acabou (thread-safe)
corrida_encerrada = threading.Event()

vencedor = None


class Sapo(threading.Thread):
    def __init__(self, nome):
        super().__init__()
        self.nome = nome
        self.posicao = 0

    def run(self):
        global vencedor

        while self.posicao < DISTANCIA:
            # Verifica se outro sapo já venceu antes de continuar
            if corrida_encerrada.is_set():
                break

            # Avança entre 1 e 5 metros
            avanco = random.randint(1, 5)
            self.posicao = min(self.posicao + avanco, DISTANCIA)

            print(f"{self.nome}: {'🐸' * (self.posicao // 2)}{self.posicao}m")

            # Dorme um tempo aleatório entre 0.1s e 0.5s
            time.sleep(random.uniform(0.1, 0.5))

        # Verifica se este sapo cruzou a linha de chegada
        if self.posicao >= DISTANCIA:
            # Lock garante que só o PRIMEIRO sapo a chegar registra a vitória
            with lock:
                if not corrida_encerrada.is_set():
                    vencedor = self.nome
                    corrida_encerrada.set()  # Sinaliza fim da corrida para as demais threads


def main():
    nomes = ["Sapo Azul", "Sapo Verde", "Sapo Amarelo", "Sapo Vermelho"]

    sapos = [Sapo(nome) for nome in nomes]

    print("=" * 50)
    print("       🏁 BEM-VINDOS À CORRIDA DOS SAPOS! 🏁")
    print(f"       Distância: {DISTANCIA} metros")
    print("=" * 50)
    print()

    # Inicia todas as threads
    for sapo in sapos:
        sapo.start()

    # Aguarda todas as threads terminarem
    for sapo in sapos:
        sapo.join()

    print()
    print("=" * 50)
    print(f"🏆 VENCEDOR: {vencedor}! 🏆")
    print("=" * 50)

    print("\nPosições finais:")
    for sapo in sapos:
        print(f"  {sapo.nome}: {sapo.posicao}m")


if __name__ == "__main__":
    main()