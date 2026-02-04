# Guia de Contribuição 🤝

Obrigado por considerar contribuir para o **Treasure Island Project**!

## 📋 Índice

- [Como Contribuir](#como-contribuir)
- [Padrões de Código](#padrões-de-código)
- [Processo de Pull Request](#processo-de-pull-request)
- [Reportar Bugs](#reportar-bugs)
- [Sugerir Melhorias](#sugerir-melhorias)

---

## Como Contribuir

1. **Fork o Projeto**
   ```bash
   # Clone seu fork
   git clone https://github.com/seu-usuario/treasure-island.git
   cd treasure-island
   ```

2. **Crie uma Branch**
   ```bash
   git checkout -b feature/MinhaNovaFeature
   ```

3. **Faça suas Alterações**
   - Siga os padrões de código (veja abaixo)
   - Adicione testes se aplicável
   - Atualize a documentação

4. **Commit suas Mudanças**
   ```bash
   git commit -m "feat: adiciona nova funcionalidade X"
   ```

5. **Push para o GitHub**
   ```bash
   git push origin feature/MinhaNovaFeature
   ```

6. **Abra um Pull Request**

---

## Padrões de Código

### Python (PEP 8)

- Use 4 espaços para indentação
- Máximo de 79 caracteres por linha
- Use docstrings para todas as funções
- Use type hints sempre que possível

**Exemplo:**
```python
def minha_funcao(parametro: str) -> bool:
    """
    Descrição breve da função.
    
    Args:
        parametro: Descrição do parâmetro
        
    Returns:
        Descrição do retorno
    """
    return True
```

### Commits Semânticos

Use prefixos nos commits:

- `feat:` - Nova funcionalidade
- `fix:` - Correção de bug
- `docs:` - Mudanças na documentação
- `style:` - Formatação (sem mudança de código)
- `refactor:` - Refatoração de código
- `test:` - Adição/correção de testes
- `chore:` - Tarefas de manutenção

**Exemplos:**
```
feat: adiciona sistema de inventário
fix: corrige validação de entrada no lago
docs: atualiza README com novos comandos
```

---

## Processo de Pull Request

1. **Certifique-se de que o código está funcionando**
   ```bash
   python treasure_island_project.py
   ```

2. **Verifique sintaxe**
   ```bash
   python -m py_compile treasure_island_project.py
   ```

3. **Atualize o README** se necessário

4. **Descreva suas mudanças** no PR:
   - O que foi alterado?
   - Por que foi alterado?
   - Como testar?

5. **Aguarde revisão** - Responda aos comentários e faça ajustes se necessário

---

## Reportar Bugs 🐛

Ao reportar bugs, inclua:

- **Descrição clara** do problema
- **Passos para reproduzir**
- **Comportamento esperado** vs **comportamento atual**
- **Screenshots** se aplicável
- **Ambiente** (OS, versão Python)

**Template:**
```markdown
## Descrição
[Descreva o bug]

## Como Reproduzir
1. Execute o jogo
2. Escolha 'esquerda'
3. [...]

## Comportamento Esperado
[O que deveria acontecer]

## Comportamento Atual
[O que acontece]

## Ambiente
- OS: Windows 10
- Python: 3.10.5
```

---

## Sugerir Melhorias 💡

Sugestões são bem-vindas! Inclua:

- **Descrição detalhada** da melhoria
- **Justificativa** - Por que é útil?
- **Exemplos** de uso
- **Possível implementação** (opcional)

---

## Ideias de Contribuição

### Iniciante
- Corrigir typos
- Melhorar mensagens de erro
- Adicionar mais emojis contextuais
- Traduzir para outros idiomas

### Intermediário
- Adicionar novos caminhos/finais
- Implementar sistema de pontuação
- Criar modo dificuldade
- Adicionar easter eggs

### Avançado
- Sistema de inventário
- Salvamento de progresso
- GUI com Tkinter
- Modo multiplayer
- Efeitos sonoros

---

## Código de Conduta

- Seja respeitoso e construtivo
- Aceite críticas de forma profissional
- Foque no que é melhor para a comunidade
- Mostre empatia com outros contribuidores

---

## Dúvidas?

- Abra uma [Issue](https://github.com/seu-usuario/treasure-island/issues)
- Entre em contato: [seu-email@exemplo.com]

---

## Reconhecimento

Todos os contribuidores serão reconhecidos no README do projeto!

---

**Obrigado por contribuir!** 🎉

---

© 2026 DBSolutions Lab - All rights reserved
