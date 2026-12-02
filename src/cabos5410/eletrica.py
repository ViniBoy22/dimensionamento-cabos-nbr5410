"""Queda de tensão, verificação de sobrecarga e de curto-circuito."""

from __future__ import annotations

import math

from .tabelas import ALFA_COBRE, ISOLACOES, R20_COBRE, normalizar_isolacao

SISTEMAS = {"mono": 2.0, "bi": 2.0, "tri": math.sqrt(3)}


def resistencia(secao: float, temperatura: float = 70.0) -> float:
    """Resistência do condutor de cobre (ohm/km) na temperatura dada.

    Corrige a resistência CC a 20 °C pelo coeficiente de temperatura.
    Não considera efeito pelicular (desprezível até 300 mm² em 60 Hz para
    estimativas de queda de tensão).
    """
    if secao not in R20_COBRE:
        raise ValueError(f"Seção {secao} mm² sem resistência tabelada")
    return R20_COBRE[secao] * (1 + ALFA_COBRE * (temperatura - 20))


def queda_tensao_percentual(
    corrente: float,
    comprimento_m: float,
    secao: float,
    tensao: float,
    sistema: str = "tri",
    fp: float = 0.92,
    reatancia_ohm_km: float = 0.08,
    temperatura_condutor: float = 70.0,
) -> float:
    """Queda de tensão em % da tensão nominal.

    ΔV = k · I · L · (R·cosφ + X·senφ)
      k = √3 (trifásico, tensão de linha) ou 2 (monofásico/bifásico).
    `tensao` é a tensão de linha (tri) ou a tensão do circuito (mono/bi).
    """
    if sistema not in SISTEMAS:
        raise ValueError(f"Sistema '{sistema}' inválido. Use: {', '.join(SISTEMAS)}")
    if not 0 < fp <= 1:
        raise ValueError("Fator de potência deve estar entre 0 e 1")
    r = resistencia(secao, temperatura_condutor)
    sen = math.sqrt(1 - fp**2)
    dv = SISTEMAS[sistema] * corrente * (comprimento_m / 1000) * (r * fp + reatancia_ohm_km * sen)
    return 100 * dv / tensao


def verifica_sobrecarga(ib: float, in_: float, iz: float, i2: float | None = None) -> bool:
    """Coordenação condutor x proteção (NBR 5410, 5.3.4.1).

    Ib ≤ In ≤ Iz  e  I2 ≤ 1,45·Iz.
    Se I2 não for informado, adota 1,45·In (disjuntores NBR NM 60898).
    """
    i2 = 1.45 * in_ if i2 is None else i2
    return ib <= in_ <= iz and i2 <= 1.45 * iz


def secao_minima_curto(icc_a: float, tempo_s: float, isolacao: str = "PVC") -> float:
    """Seção mínima (mm²) que suporta o curto-circuito: S ≥ I·√t / k."""
    iso = normalizar_isolacao(isolacao)
    if tempo_s <= 0 or icc_a <= 0:
        raise ValueError("Corrente e tempo de curto devem ser positivos")
    return icc_a * math.sqrt(tempo_s) / ISOLACOES[iso]["k_curto"]
