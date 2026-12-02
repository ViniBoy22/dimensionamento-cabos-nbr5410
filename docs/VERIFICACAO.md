# Conferência dos dados contra a NBR 5410:2004

Os dados numéricos da biblioteca precisam ser conferidos linha a linha contra a norma antes da versão 1.0.
Marque cada item quando conferido e indique quem conferiu.

| Dado | Arquivo | Referência | Status |
|---|---|---|---|
| Capacidade de condução — PVC, cobre | `src/cabos5410/tabelas.py` (`_PVC_COBRE`) | Tabela 36 | ⬜ a conferir |
| Capacidade de condução — EPR/XLPE, cobre | `src/cabos5410/tabelas.py` (`_EPR_XLPE_COBRE`) | Tabela 37 | ⬜ a conferir |
| Fator de temperatura (fórmula) | `src/cabos5410/fatores.py` | Tabela 40 | ⬜ a conferir |
| Fator de agrupamento | `src/cabos5410/fatores.py` | Tabela 42 | ⬜ a conferir |
| Seções mínimas | `src/cabos5410/dimensionamento.py` | 6.2.6.1.1 / Tabela 47 | ⬜ a conferir |
| Constante k de curto-circuito | `src/cabos5410/tabelas.py` | Tabela 30 | ⬜ a conferir |
| Neutro reduzido | `src/cabos5410/neutro_pe.py` | 6.2.6.2 / Tabela 48 | ⬜ a conferir |
| Condutor de proteção | `src/cabos5410/neutro_pe.py` | Tabela 58 | ⬜ a conferir |
| Condutores em paralelo (agrupamento e PE) | `src/cabos5410/dimensionamento.py` | 6.2.5.7 | ⬜ a conferir |
| Resistência a 20 °C | `src/cabos5410/tabelas.py` | NBR NM 280 | ⬜ a conferir |

Encontrou divergência? Abra uma issue com a seção, o método, o valor atual e o valor da norma.
