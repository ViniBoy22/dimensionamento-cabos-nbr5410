# Changelog

## 0.3.0
- Condutores em paralelo por fase (`condutores_por_fase`, CLI `--paralelo`): corrente dividida entre os condutores,
  cada condutor em paralelo conta como um circuito no agrupamento, PE pela seção total.

## 0.2.0
- Seção do condutor neutro, com redução pela Tabela 48 quando a 3ª harmônica não passa de 15 %.
- Seção mínima do condutor de proteção (PE) pela Tabela 58.
- `Resultado` e a CLI mostram neutro e PE; nova opção `--harmonica`.

## 0.1.0
- Versão inicial: capacidade de condução (PVC, EPR, XLPE; métodos A1 a D), fatores de temperatura
  e de agrupamento, queda de tensão, critério de curto-circuito, verificação de sobrecarga e CLI.
