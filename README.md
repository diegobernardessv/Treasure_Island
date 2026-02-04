# 🏝️ Treasure Island Project

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Complete-success.svg)

Um jogo de aventura interativo baseado em texto onde você precisa fazer escolhas estratégicas para encontrar o tesouro perdido na Ilha do Tesouro.

---

## 📖 Sobre o Projeto

**Treasure Island** é um jogo narrativo de aventura desenvolvido em Python que desafia suas habilidades de tomada de decisão. Você acorda em uma praia misteriosa e deve navegar por uma série de escolhas perigosas para encontrar o tesouro escondido.

### 🎯 Características

- ✨ **Interface de Texto Imersiva**: Arte ASCII e narrativa envolvente
- 🎮 **Múltiplos Finais**: Suas escolhas determinam seu destino
- 🔄 **Rejogabilidade**: Sistema de replay integrado
- 🛡️ **Validação Robusta**: Tratamento de entradas inválidas
- 📝 **Código Limpo**: Seguindo PEP 8 e boas práticas Python
- 🎨 **Emojis Contextuais**: Experiência visual aprimorada

---

## 🚀 Como Jogar

### Pré-requisitos

- Python 3.8 ou superior

### Instalação

1. Clone ou faça download do repositório:
```bash
git clone <seu-repositorio>
cd "Treasure Island Project"
```

2. Execute o jogo:
```bash
python treasure_island_project.py
```

### 🎲 Mecânica do Jogo

O jogo apresenta três desafios principais:

1. **🌳 A Bifurcação da Selva**
   - Escolha entre o caminho da esquerda ou direita
   - Atalhos: `e` (esquerda) ou `d` (direita)

2. **🌊 O Lago Sombrio**
   - Decida como atravessar o lago perigoso
   - Opções: `nadar` ou `barco` (atalhos: `n` ou `b`)

3. **🚪 As Três Portas Místicas**
   - Escolha a porta certa para encontrar o tesouro
   - Opções: `vermelha`, `azul` ou `amarela` (atalhos: `v`, `z` ou `a`)

### 💡 Dica
Nem sempre o caminho mais óbvio é o mais seguro! Observe os detalhes da narrativa.

---

## 🏗️ Estrutura do Código

```python
treasure_island_project.py
├── Constantes e Configurações
├── Funções Auxiliares
│   ├── limpar_tela()
│   ├── introducao()
│   ├── game_over()
│   └── vitoria()
├── Funções de Gameplay
│   ├── escolher_porta()
│   ├── beira_do_lago()
│   └── iniciar_jogo()
└── main()
```

### 📦 Componentes Principais

| Função | Descrição |
|--------|-----------|
| `main()` | Controla o loop principal e replay |
| `iniciar_jogo()` | Gerencia o fluxo do jogo |
| `beira_do_lago()` | Segunda etapa da aventura |
| `escolher_porta()` | Desafio final |
| `game_over()` | Tela de derrota |
| `vitoria()` | Tela de vitória |

---

## 🎨 Melhorias Implementadas

### ✅ Versão 1.0.0

- [x] Type hints em todas as funções
- [x] Validação robusta de entrada do usuário
- [x] Atalhos de comandos (e, d, n, b, v, a, z)
- [x] Feedback visual com emojis
- [x] Tratamento de interrupção (Ctrl+C)
- [x] Docstrings detalhadas
- [x] Separação de responsabilidades
- [x] Constantes configuráveis
- [x] Mensagens de erro informativas
- [x] Loop de replay melhorado

---

## 📸 Screenshots

### Tela Inicial
```
 _                                     _     _                 _
| |                                   (_)   | |               | |
| |_ _ __ ___  __ _ ___ _   _ _ __ ___ _ ___| | __ _ _ __   __| |
| __| '__/ _ \/ _` / __| | | | '__/ _ \ / __| |/ _` | '_ \ / _` |
| |_| | |  __/ (_| \__ \ |_| | | |  __/ \__ \ | (_| | | | | (_| |
 \__|_|  \___|\__,_|___/\__,_|_|  \___|_|___/_|\__,_|_| |_|\__,_|

============================================================
            === Bem-vindo à Ilha do Tesouro ===
           === Sua missão é encontrar o ouro ===
============================================================
```

### Tela de Vitória
```
     ⭐ VOCÊ VENCEU! ⭐
[Arte ASCII do Tesouro]
```

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.8+**
  - `time` - Para delays narrativos
  - `typing` - Para type hints

---

## 📚 Aprendizados

Este projeto demonstra:

1. **Estruturas de Controle**: Uso de condicionais e loops
2. **Funções**: Modularização e reutilização de código
3. **Type Hints**: Tipagem estática em Python
4. **Validação de Entrada**: Tratamento robusto de input do usuário
5. **UX em Terminal**: Criação de experiência envolvente no console

---

## 🔮 Futuras Melhorias

- [ ] Sistema de inventário
- [ ] Mais caminhos e finais alternativos
- [ ] Sistema de pontuação
- [ ] Modo dificuldade (com tempo limite)
- [ ] Salvamento de progresso
- [ ] Modo história expandida
- [ ] Efeitos sonoros (opcional)
- [ ] Versão GUI com Tkinter/PyGame

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/NovaFeature`)
5. Abra um Pull Request

---

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

---

## 👨‍💻 Autor

**Diego Bernardes**

- 💼 [DBSolutions Lab](#)
- 📧 Email: [diegobernardessv@gmail.com]
- 🔗 LinkedIn: [https://www.linkedin.com/in/diegobernardessv/]

---

## 🙏 Agradecimentos

- Inspirado em clássicos jogos de aventura baseados em texto
- Arte ASCII gerada com ferramentas online
- Comunidade Python pelo suporte contínuo

---

<div align="center">

### © 2026 DBSolutions Lab - All rights reserved

**Software Engineering & SaaS Development by Diego Bernardes**

Built with Resilience and Passion - **Version 1.0.0**

---

⭐ Se você gostou deste projeto, considere dar uma estrela!

</div>
