"""Seção do condutor neutro e do condutor de proteção (PE)."""

from __future__ import annotations

from .tabelas import SECOES

# Seção reduzida do neutro em circuitos trifásicos (NBR 5410, Tabela 48),
# condutores de cobre. Fase (mm²) -> neutro (mm²).
_NEUTRO_REDUZIDO = {
    35: 25, 50: 25, 70: 35, 95: 50, 120: 70, 150: 70,
    185: 95, 240: 120, 300: 150,
}


def secao_neutro(
    secao_fase: float,
    sistema: str = "tri",
    taxa_terceira_harmonica_pct: float = 0.0,
    neutro_protegido: bool = True,
) -> float:
    """Seção do condutor neutro (NBR 5410, 6.2.6.2).

    - Circuitos monofásicos e bifásicos: neutro igual à fase.
    - Trifásicos com fase até 25 mm²: neutro igual à fase.
    - Trifásicos com fase acima de 25 mm²: o neutro pode ser reduzido pela
      Tabela 48 quando a taxa de 3ª harmônica não passa de 15 % e o neutro
      está protegido contra sobrecorrentes.
    - Taxa de 3ª harmônica acima de 33 %: o neutro pode precisar ser MAIOR
      que a fase (6.2.6.2.4) — esta função não reduz e avisa com ValueError,
      porque o cálculo exige a corrente de neutro real.
    """
    if secao_fase not in SECOES:
        raise ValueError(f"Seção {secao_fase} mm² fora da tabela")
    if taxa_terceira_harmonica_pct > 33:
        raise ValueError(
            "Taxa de 3ª harmônica acima de 33 %: dimensione o neutro pela corrente "
            "de neutro (NBR 5410, 6.2.6.2.4 e Anexo F)"
        )
    if sistema != "tri" or secao_fase <= 25:
        return secao_fase
    if taxa_terceira_harmonica_pct <= 15 and neutro_protegido:
        return float(_NEUTRO_REDUZIDO[secao_fase])
    return secao_fase


def secao_pe(secao_fase: float) -> float:
    """Seção mínima do condutor de proteção (NBR 5410, Tabela 58),
    mesmo material da fase.

    S ≤ 16 mm²: PE = S;  16 < S ≤ 35 mm²: PE = 16 mm²;  S > 35 mm²: PE = S/2,
    arredondado para a seção padronizada imediatamente superior.
    """
    if secao_fase <= 0:
        raise ValueError("Seção da fase deve ser positiva")
    if secao_fase <= 16:
        alvo = secao_fase
    elif secao_fase <= 35:
        alvo = 16
    else:
        alvo = secao_fase / 2
    for s in SECOES:
        if s >= alvo:
            return float(s)
    raise ValueError(f"Seção {secao_fase} mm² fora da tabela")
