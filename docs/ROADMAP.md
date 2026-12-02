# Roadmap

## Feito
- v0.1 — capacidade de condução, fatores de temperatura e agrupamento, queda de tensão, curto-circuito, CLI.
- v0.2 — seção do condutor neutro (Tabela 48) e do condutor de proteção (Tabela 58).
- v0.3 — condutores em paralelo por fase.

## Próximas versões

Itens marcados com 🟢 são bons para quem está começando (`good first issue`).

## v0.4
- 🟢 Adicionar exemplos práticos em `docs/exemplos.md` (residencial, motor, alimentador de QDC).
- 🟢 Saída da CLI em JSON (`--json`) para integrar com planilhas e outras ferramentas.
- 🟢 Validar entradas negativas ou nulas com mensagens claras.
- Condutores de **alumínio** (Tabelas 36 e 37, colunas de alumínio).
- Métodos de instalação **E, F e G** (Tabelas 38 e 39).
- Fatores de agrupamento para bandejas perfuradas e leitos (Tabelas 43 a 45).

## v0.5
- Fator de correção para **resistividade térmica do solo** diferente de 2,5 K.m/W (Tabela 41).
- Efeito das **harmônicas** no neutro (Anexo F).

## v1.0
- Todos os dados conferidos (veja [VERIFICACAO.md](VERIFICACAO.md)).
- Publicação no PyPI.
- Interface web simples (HTML estático) usando a biblioteca via Pyodide.
