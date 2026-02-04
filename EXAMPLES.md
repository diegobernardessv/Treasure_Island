# 🎮 Exemplos de Gameplay - Treasure Island

Este documento mostra diferentes cenários de jogo e seus resultados.

---

## 🏆 Caminho da Vitória

```
👉 Qual caminho você quer seguir? (esquerda/direita ou e/d): esquerda

🌊 O caminho da esquerda te leva à beira de um grande lago de águas escuras.
🏝️  No meio do lago, você avista uma pequena ilha com o que parece ser um templo.
🚣 A água parece perigosa, mas você vê um pequeno barco a remo amarrado a uma árvore.

👉 Você tenta NADAR através do lago ou usa o BARCO? (nadar/barco ou n/b): barco

🚣 Após uma curta viagem, o barco chega à ilha central.
🏛️  Você encontra as ruínas de um templo antigo. Na entrada, três portas se apresentam:

🔴 Uma porta VERMELHA, coberta de runas que parecem pulsar com calor.
🔵 Uma porta AZUL, de onde emana um frio sobrenatural e um silêncio profundo.
🟡 Uma porta AMARELA, que brilha com uma luz quente e convidativa.

👉 Qual porta você escolhe? (vermelha/azul/amarela ou v/a/z): amarela

[ARTE ASCII DO TESOURO]
🎉 Parabéns! Você superou os perigos da ilha e encontrou o tesouro perdido!
✨ VOCÊ VENCEU! ✨
```

**Solução rápida com atalhos:** `e` → `b` → `a`

---

## ☠️ Cenários de Game Over

### 1. Caminho Direito - Penhasco Mortal

```
👉 Qual caminho você quer seguir? (esquerda/direita ou e/d): direita

============================================================
💀 O caminho da direita leva a um penhasco escondido. Você cai para a morte. ⛰️
                    ☠️  GAME OVER ☠️
============================================================
```

### 2. Nadando no Lago

```
👉 Qual caminho você quer seguir? (esquerda/direita ou e/d): esquerda
👉 Você tenta NADAR através do lago ou usa o BARCO? (nadar/barco ou n/b): nadar

============================================================
💀 Assim que você entra na água, criaturas sombrias te puxam para o fundo. 🐙
                    ☠️  GAME OVER ☠️
============================================================
```

### 3. Porta Vermelha - Fogo Mortal

```
👉 Qual caminho você quer seguir? (esquerda/direita ou e/d): e
👉 Você tenta NADAR através do lago ou usa o BARCO? (nadar/barco ou n/b): b
👉 Qual porta você escolhe? (vermelha/azul/amarela ou v/a/z): vermelha

============================================================
💀 Ao tocar na porta vermelha, ela explode em chamas. Você foi consumido pelo fogo. 🔥
                    ☠️  GAME OVER ☠️
============================================================
```

### 4. Porta Azul - Vácuo Escuro

```
👉 Qual porta você escolhe? (vermelha/azul/amarela ou v/a/z): azul

============================================================
💀 A porta azul se abre para um vácuo escuro. Você é sugado para o nada. ❄️
                    ☠️  GAME OVER ☠️
============================================================
```

---

## 🔄 Sistema de Validação

### Entrada Inválida - Primeira Escolha

```
👉 Qual caminho você quer seguir? (esquerda/direita ou e/d): frente
⚠️  Opção inválida! Escolha: esquerda ou direita (ou e/d)

👉 Qual caminho você quer seguir? (esquerda/direita ou e/d): meio
⚠️  Opção inválida! Escolha: esquerda ou direita (ou e/d)

👉 Qual caminho você quer seguir? (esquerda/direita ou e/d): esquerda
[Continua o jogo...]
```

### Entrada Inválida - Lago

```
👉 Você tenta NADAR através do lago ou usa o BARCO? (nadar/barco ou n/b): voar
⚠️  Opção inválida! Escolha: nadar ou barco (ou n/b)

👉 Você tenta NADAR através do lago ou usa o BARCO? (nadar/barco ou n/b): pular
⚠️  Opção inválida! Escolha: nadar ou barco (ou n/b)

👉 Você tenta NADAR através do lago ou usa o BARCO? (nadar/barco ou n/b): barco
[Continua o jogo...]
```

### Entrada Inválida - Portas

```
👉 Qual porta você escolhe? (vermelha/azul/amarela ou v/a/z): verde
⚠️  Opção inválida! Escolha: vermelha, azul ou amarela (ou v/a/z)

👉 Qual porta você escolhe? (vermelha/azul/amarela ou v/a/z): preta
⚠️  Opção inválida! Escolha: vermelha, azul ou amarela (ou v/a/z)

👉 Qual porta você escolhe? (vermelha/azul/amarela ou v/a/z): amarela
[VITÓRIA!]
```

---

## 🎯 Atalhos Disponíveis

| Comando Completo | Atalho | Resultado |
|-----------------|--------|-----------|
| `esquerda` | `e` | Vai para o lago |
| `direita` | `d` | Game Over (penhasco) |
| `nadar` | `n` | Game Over (criaturas) |
| `barco` | `b` | Vai para as portas |
| `vermelha` | `v` | Game Over (fogo) |
| `azul` | `z` | Game Over (vácuo) |
| `amarela` | `a` | VITÓRIA! |

---

## 🔄 Sistema de Replay

### Jogar Novamente - Sim

```
Deseja jogar novamente? (s/n): s
[Jogo reinicia...]
```

### Jogar Novamente - Não

```
Deseja jogar novamente? (s/n): n

============================================================
🎮 Obrigado por se aventurar na Ilha do Tesouro!
© 2026 DBSolutions Lab - All rights reserved.
Software Engineering & SaaS Development by Diego Bernardes
© 2026 | Built with Resilience and Passion
============================================================
```

### Validação de Replay

```
Deseja jogar novamente? (s/n): talvez
⚠️  Opção inválida! Digite 's' para sim ou 'n' para não.

Deseja jogar novamente? (s/n): sim
[Jogo reinicia...]
```

---

## 🎲 Todas as Combinações Possíveis

| Escolha 1 | Escolha 2 | Escolha 3 | Resultado |
|-----------|-----------|-----------|-----------|
| esquerda | barco | amarela | ✅ VITÓRIA |
| esquerda | barco | vermelha | ❌ Game Over (fogo) |
| esquerda | barco | azul | ❌ Game Over (vácuo) |
| esquerda | nadar | - | ❌ Game Over (criaturas) |
| direita | - | - | ❌ Game Over (penhasco) |

**Total de finais:** 5 (1 vitória + 4 derrotas)

---

## 💡 Dicas para Jogadores

1. **Observe os detalhes** - A narrativa dá pistas sobre o caminho certo
2. **Confie nos instintos** - Nem sempre o óbvio é o correto
3. **Use atalhos** - Mais rápido para rejogar: `e` → `b` → `a`
4. **Explore todos os finais** - Descubra todas as formas de perder!

---

## 🏅 Desafios

### Speedrun
Tente vencer no menor tempo possível usando atalhos!

### Completionista
Veja todos os 5 finais diferentes do jogo.

### Sem Erros
Vença sem nenhuma entrada inválida.

---

© 2026 DBSolutions Lab - All rights reserved
