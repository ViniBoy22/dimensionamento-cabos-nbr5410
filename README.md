# cabos5410

[![testes](https://github.com/ViniBoy22/dimensionamento-cabos-nbr5410/actions/workflows/testes.yml/badge.svg)](https://github.com/ViniBoy22/dimensionamento-cabos-nbr5410/actions/workflows/testes.yml)
[![Licença: MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue.svg)](LICENSE)

Biblioteca Python e linha de comando para **dimensionar condutores de cobre de baixa tensão conforme a NBR 5410**.

Escolhe a menor seção que atende, ao mesmo tempo, a:

- **seção mínima** por tipo de circuito (força, iluminação, sinalização);
- **capacidade de condução de corrente**, com fatores de temperatura e de agrupamento;
- **queda de tensão** máxima admitida;
- **curto-circuito** (critério térmico, `S ≥ I·√t / k`), quando informado.

Também verifica a **coordenação condutor × proteção** (`Ib ≤ In ≤ Iz` e `I2 ≤ 1,45·Iz`) e indica a seção do
**neutro** (com redução pela Tabela 48 quando permitida) e do **condutor de proteção (PE)**.

> ⚠️ **Status: versão 0.3 (alfa).** Os valores de tabela ainda estão em conferência contra o texto da norma
> (veja [docs/VERIFICACAO.md](docs/VERIFICACAO.md)). Use como apoio, não como substituto da memória de cálculo
> assinada por um profissional habilitado.

## Instalação

```bash
pip install git+https://github.com/ViniBoy22/dimensionamento-cabos-nbr5410
```

## Uso rápido

### Linha de comando

```bash
cabos5410 --corrente 120 --comprimento 80 --tensao 380 \
          --metodo C --isolacao XLPE --temperatura 40 \
          --agrupados 3 --arranjo camada_parede
```

```
Seção escolhida: 50 mm² (critério determinante: capacidade de condução)
Capacidade corrigida Iz: 128.7 A
Queda de tensão: 2.12 %
Fatores: temperatura 0.91 | agrupamento 0.79
Neutro: 25 mm² | PE: 25 mm²
Seção mínima por critério:
  - seção mínima: 2.5 mm²
  - capacidade de condução: 50 mm²
  - queda de tensão: 25 mm²
```

### Python

```python
from cabos5410 import Circuito, dimensionar, verifica_sobrecarga

r = dimensionar(Circuito(
    corrente=120, comprimento_m=80, tensao=380, sistema="tri",
    metodo="C", isolacao="XLPE", temperatura=40,
    circuitos_agrupados=3, arranjo="camada_parede",
))
print(r.secao, r.criterio, round(r.iz, 1))   # 50 capacidade de condução 128.7

verifica_sobrecarga(ib=120, in_=125, iz=r.iz)  # True
```

Funções avulsas: `capacidade_conducao`, `fator_temperatura`, `fator_agrupamento`,
`queda_tensao_percentual`, `resistencia`, `secao_minima_curto`, `verifica_sobrecarga`,
`secao_neutro`, `secao_pe`.

## O que está coberto

| Item | Cobertura |
|---|---|
| Condutor | Cobre |
| Isolação | PVC (70 °C), EPR e XLPE (90 °C) |
| Métodos de instalação | A1, A2, B1, B2, C, D |
| Seções | 0,5 a 300 mm² |
| Sistemas | Monofásico, bifásico, trifásico |
| Agrupamento | Feixe (métodos A–F) e camada única em parede (método C) |
| Paralelo | Vários condutores por fase (`condutores_por_fase` / `--paralelo`) |

## Limitações conhecidas

- Ainda não há condutores de **alumínio** nem métodos **E, F e G** (bandejas perfuradas, leitos).
- A queda de tensão usa resistência CC corrigida pela temperatura, sem efeito pelicular,
  e uma reatância padrão de 0,08 Ω/km (ajustável).
- Não trata o dimensionamento do neutro com harmônicas acima de 33 %.
- Com condutores em paralelo, o critério de curto-circuito considera a corrente de curto total em cada condutor (conservador).

Essas são boas oportunidades de contribuição — veja o [roadmap](docs/ROADMAP.md).

## Contribuindo

Contribuições são muito bem-vindas, principalmente de quem trabalha com projeto elétrico.
Leia o [CONTRIBUTING.md](CONTRIBUTING.md) e procure as issues marcadas com `good first issue`.

```bash
git clone https://github.com/ViniBoy22/dimensionamento-cabos-nbr5410
cd dimensionamento-cabos-nbr5410
pip install -e ".[dev]"
pytest
```

## Aviso

A NBR 5410 é publicada pela ABNT. Este projeto não reproduz o texto da norma; usa apenas os dados
numéricos necessários ao cálculo. Consulte sempre a norma vigente.

## Licença

[MIT](LICENSE)
