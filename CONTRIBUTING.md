# Como contribuir

Obrigado pelo interesse! Este projeto é feito por e para quem trabalha com instalações elétricas.

## Formas de ajudar

- **Conferir tabelas** contra a norma — veja [docs/VERIFICACAO.md](docs/VERIFICACAO.md).
- **Reportar erros de cálculo**: abra uma issue com os dados de entrada, o resultado obtido e o esperado (com a referência da norma).
- **Implementar itens do [roadmap](docs/ROADMAP.md)**.
- **Melhorar a documentação** e adicionar exemplos práticos.

## Fluxo de trabalho

1. Faça um fork e crie um branch: `git checkout -b minha-melhoria`.
2. Instale em modo de desenvolvimento: `pip install -e ".[dev]"`.
3. Escreva testes para o que mudou e rode `pytest`.
4. Abra um pull request descrevendo **o que** mudou e **qual item da norma** sustenta a mudança.

## Convenções

- Código, nomes de funções e mensagens em **português**.
- Todo valor numérico vindo da norma precisa indicar a tabela ou item de origem em comentário.
- Uma mudança por pull request — PRs pequenos são revisados mais rápido.

## Conduta

Seja respeitoso. Discordâncias técnicas são resolvidas com referência à norma, não com argumento de autoridade.
