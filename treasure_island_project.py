"""
Treasure Island Project
Um jogo de aventura interativo baseado em texto.

© 2026 DBSolutions Lab - All rights reserved.
Software Engineering & SaaS Development by Diego Bernardes
"""

import time
from typing import NoReturn

# Constantes do jogo
OPCOES_VALIDAS_CAMINHO = ['esquerda', 'direita', 'e', 'd']
OPCOES_VALIDAS_LAGO = ['nadar', 'barco', 'n', 'b']
OPCOES_VALIDAS_PORTA = ['vermelha', 'azul', 'amarela', 'v', 'a', 'z']
OPCOES_VALIDAS_JOGAR_NOVAMENTE = ['s', 'sim', 'n', 'nao', 'não']


def limpar_tela() -> None:
    """Adiciona espaço para melhor visualização."""
    print("\n" * 2)


def introducao() -> None:
    """Exibe a introdução do jogo com arte ASCII e narrativa inicial."""
    limpar_tela()
    print(r''' _                                     _     _                 _
| |                                   (_)   | |               | |
| |_ _ __ ___  __ _ ___ _   _ _ __ ___ _ ___| | __ _ _ __   __| |
| __| '__/ _ \/ _` / __| | | | '__/ _ \ / __| |/ _` | '_ \ / _` |
| |_| | |  __/ (_| \__ \ |_| | | |  __/ \__ \ | (_| | | | | (_| |
 \__|_|  \___|\__,_|___/\__,_|_|  \___|_|___/_|\__,_|_| |_|\__,_|''')
    print("\n" + "="*60)
    print("=== Bem-vindo à Ilha do Tesouro ===".center(60))
    print("=== Sua missão é encontrar o ouro ===".center(60))
    print("="*60 + "\n")
    print("© 2026 DBSolutions Lab - Version 1.0.0\n")
    time.sleep(2)
    print("🏝️  Você acorda em uma praia desconhecida, com a memória turva...")
    time.sleep(2)
    print("🌴  À sua frente, a selva densa se ergue, e um caminho se divide em dois.")
    time.sleep(1)


def game_over(mensagem: str) -> NoReturn:
    """
    Finaliza o jogo em caso de derrota.
    
    Args:
        mensagem: Mensagem descrevendo como o jogador perdeu
    """
    print("\n" + "="*60)
    print(f"💀 {mensagem}")
    print("☠️  GAME OVER ☠️".center(60))
    print("="*60)
    raise SystemExit


def vitoria() -> NoReturn:
    """Exibe a tela de vitória com arte ASCII do tesouro."""
    print("\n" + "="*60)
    print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"--._o_._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/____/______/______/______/
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
    print("🎉 Parabéns! Você superou os perigos da ilha e encontrou o tesouro perdido!")
    print("✨ VOCÊ VENCEU! ✨".center(60))
    print("="*60)
    raise SystemExit


def escolher_porta() -> NoReturn:
    """
    Terceira etapa: escolha entre três portas.
    
    O jogador deve escolher a porta amarela para vencer.
    """
    time.sleep(1)
    print("\n" + "-"*60)
    print("🚣 Após uma curta viagem, o barco chega à ilha central.")
    time.sleep(2)
    print("🏛️  Você encontra as ruínas de um templo antigo. Na entrada, três portas se apresentam:")
    print("\n🔴 Uma porta VERMELHA, coberta de runas que parecem pulsar com calor.")
    print("🔵 Uma porta AZUL, de onde emana um frio sobrenatural e um silêncio profundo.")
    print("🟡 Uma porta AMARELA, que brilha com uma luz quente e convidativa.")
    time.sleep(1)
    
    while True:
        escolha = input("\n👉 Qual porta você escolhe? (vermelha/azul/amarela ou v/a/z): ").lower().strip()
        
        if escolha in ['amarela', 'a']:
            vitoria()
        elif escolha in ['vermelha', 'v']:
            game_over("Ao tocar na porta vermelha, ela explode em chamas. Você foi consumido pelo fogo. 🔥")
        elif escolha in ['azul', 'z']:
            game_over("A porta azul se abre para um vácuo escuro. Você é sugado para o nada. ❄️")
        else:
            print("⚠️  Opção inválida! Escolha: vermelha, azul ou amarela (ou v/a/z)")
            continue


def beira_do_lago() -> NoReturn:
    """
    Segunda etapa: decisão no lago.
    
    O jogador deve escolher o barco para continuar.
    """
    time.sleep(1)
    print("\n" + "-"*60)
    print("🌊 O caminho da esquerda te leva à beira de um grande lago de águas escuras.")
    time.sleep(2)
    print("🏝️  No meio do lago, você avista uma pequena ilha com o que parece ser um templo.")
    time.sleep(1)
    print("🚣 A água parece perigosa, mas você vê um pequeno barco a remo amarrado a uma árvore.")

    while True:
        escolha = input("\n👉 Você tenta NADAR através do lago ou usa o BARCO? (nadar/barco ou n/b): ").lower().strip()

        if escolha in ['barco', 'b']:
            escolher_porta()
        elif escolha in ['nadar', 'n']:
            game_over("Assim que você entra na água, criaturas sombrias te puxam para o fundo. 🐙")
        else:
            print("⚠️  Opção inválida! Escolha: nadar ou barco (ou n/b)")
            continue


def iniciar_jogo() -> NoReturn:
    """
    Inicia o jogo e controla o fluxo principal.
    
    Primeira decisão: escolher entre esquerda ou direita.
    """
    introducao()
    
    while True:
        escolha = input("\n👉 Qual caminho você quer seguir? (esquerda/direita ou e/d): ").lower().strip()

        if escolha in ['esquerda', 'e']:
            beira_do_lago()
        elif escolha in ['direita', 'd']:
            game_over("O caminho da direita leva a um penhasco escondido. Você cai para a morte. ⛰️")
        else:
            print("⚠️  Opção inválida! Escolha: esquerda ou direita (ou e/d)")
            continue


def main() -> None:
    """Função principal que executa o loop do jogo."""
    print("\n" + "="*60)
    print("TREASURE ISLAND".center(60))
    print("="*60)
    
    while True:
        try:
            iniciar_jogo()
        except (KeyboardInterrupt, SystemExit):
            print("\n" + "="*60)
            jogar_novamente = input("\nDeseja jogar novamente? (s/n): ").lower().strip()
            
            if jogar_novamente in ['s', 'sim']:
                continue
            elif jogar_novamente in ['n', 'nao', 'não']:
                print("\n" + "="*60)
                print("🎮 Obrigado por se aventurar na Ilha do Tesouro!")
                print("© 2026 DBSolutions Lab - All rights reserved.")
                print("Software Engineering & SaaS Development by Diego Bernardes")
                print("Built with Resilience and Passion - Version 1.0.0")
                print("="*60 + "\n")
                break
            else:
                print("⚠️  Opção inválida! Digite 's' para sim ou 'n' para não.")


if __name__ == "__main__":
    main()
