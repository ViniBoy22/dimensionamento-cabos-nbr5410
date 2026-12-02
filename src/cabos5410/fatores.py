"""Fatores de correção da capacidade de condução de corrente."""

from __future__ import annotations

import math

from .tabelas import ISOLACOES, normalizar_isolacao, normalizar_metodo

# Fatores de agrupamento (NBR 5410, Tabela 42).
# "feixe": cabos agrupados em feixe, no ar ou embutidos (métodos A a F).
# "camada_parede": camada única em parede, piso ou bandeja não perfurada (método C).
_AGRUPAMENTO = {
    "feixe": [1.00, 0.80, 0.70, 0.65, 0.60, 0.57, 0.54, 0.52,
              0.50, 0.50, 0.50, 0.45, 0.45, 0.45, 0.45,
              0.41, 0.41, 0.41, 0.41, 0.38],
    "camada_parede": [1.00, 0.85, 0.79, 0.75, 0.73, 0.72, 0.72, 0.71, 0.70],
}


def fator_temperatura(temperatura: float, isolacao: str = "PVC", metodo: str = "B1") -> float:
    """Fator de correção de temperatura (ambiente ou do solo).

    Usa a relação k = sqrt((θmax − θ) / (θmax − θref)), que dá os mesmos
    valores da NBR 5410, Tabela 40, arredondados a duas casas.
    θref = 20 °C para o método D (solo) e 30 °C para os demais (ar).
    """
    iso = normalizar_isolacao(isolacao)
    met = normalizar_metodo(metodo)
    temp_max = ISOLACOES[iso]["temp_max"]
    temp_ref = 20 if met == "D" else 30
    if temperatura >= temp_max:
        raise ValueError(
            f"Temperatura {temperatura} °C igual ou acima do limite da isolação {iso} ({temp_max} °C)"
        )
    return round(math.sqrt((temp_max - temperatura) / (temp_max - temp_ref)), 2)


def fator_agrupamento(circuitos: int, arranjo: str = "feixe") -> float:
    """Fator de agrupamento para N circuitos (NBR 5410, Tabela 42)."""
    if circuitos < 1:
        raise ValueError("Número de circuitos deve ser pelo menos 1")
    if arranjo not in _AGRUPAMENTO:
        raise ValueError(f"Arranjo '{arranjo}' não suportado. Use: {', '.join(_AGRUPAMENTO)}")
    fatores = _AGRUPAMENTO[arranjo]
    return fatores[min(circuitos, len(fatores)) - 1]
