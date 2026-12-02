"""cabos5410 — dimensionamento de condutores de baixa tensão conforme a NBR 5410."""

from .dimensionamento import Circuito, Resultado, dimensionar
from .eletrica import (
    queda_tensao_percentual,
    resistencia,
    secao_minima_curto,
    verifica_sobrecarga,
)
from .fatores import fator_agrupamento, fator_temperatura
from .neutro_pe import secao_neutro, secao_pe
from .tabelas import SECOES, capacidade_conducao

__version__ = "0.2.0"

__all__ = [
    "Circuito", "Resultado", "dimensionar",
    "capacidade_conducao", "fator_temperatura", "fator_agrupamento",
    "queda_tensao_percentual", "resistencia", "secao_minima_curto",
    "verifica_sobrecarga", "secao_neutro", "secao_pe", "SECOES", "__version__",
]
