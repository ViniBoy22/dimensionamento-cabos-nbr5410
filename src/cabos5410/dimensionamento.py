"""Dimensionamento completo de um circuito de baixa tensão."""

from __future__ import annotations

from dataclasses import dataclass, field

from .eletrica import queda_tensao_percentual, secao_minima_curto
from .fatores import fator_agrupamento, fator_temperatura
from .neutro_pe import secao_neutro, secao_pe
from .tabelas import ISOLACOES, SECOES, capacidade_conducao, normalizar_isolacao

SECAO_MINIMA = {"iluminacao": 1.5, "forca": 2.5, "sinalizacao": 0.5}


@dataclass
class Circuito:
    corrente: float                 # corrente de projeto Ib (A)
    comprimento_m: float
    tensao: float                   # tensão de linha (tri) ou do circuito (mono/bi), V
    sistema: str = "tri"            # "tri", "bi" ou "mono"
    metodo: str = "B1"
    isolacao: str = "PVC"
    temperatura: float | None = None  # ambiente (ar) ou solo (método D); padrão = referência
    circuitos_agrupados: int = 1
    arranjo: str = "feixe"
    fp: float = 0.92
    reatancia_ohm_km: float = 0.08
    queda_max_pct: float = 4.0
    tipo: str = "forca"             # "forca", "iluminacao" ou "sinalizacao"
    icc_a: float | None = None      # corrente de curto presumida (A)
    tempo_curto_s: float | None = None
    taxa_terceira_harmonica_pct: float = 0.0


@dataclass
class Resultado:
    secao: float
    criterio: str
    iz: float
    queda_pct: float
    fator_temperatura: float
    fator_agrupamento: float
    secoes_por_criterio: dict = field(default_factory=dict)
    secao_neutro: float | None = None
    secao_pe: float | None = None

    def resumo(self) -> str:
        linhas = [
            f"Seção escolhida: {self.secao:g} mm² (critério determinante: {self.criterio})",
            f"Capacidade corrigida Iz: {self.iz:.1f} A",
            f"Queda de tensão: {self.queda_pct:.2f} %",
            f"Fatores: temperatura {self.fator_temperatura:.2f} | agrupamento {self.fator_agrupamento:.2f}",
            f"Neutro: {self.secao_neutro:g} mm² | PE: {self.secao_pe:g} mm²",
            "Seção mínima por critério:",
        ]
        linhas += [f"  - {k}: {v:g} mm²" for k, v in self.secoes_por_criterio.items()]
        return "\n".join(linhas)


def _condutores_carregados(sistema: str) -> int:
    return 3 if sistema == "tri" else 2


def dimensionar(c: Circuito) -> Resultado:
    """Escolhe a menor seção que atende a todos os critérios."""
    iso = normalizar_isolacao(c.isolacao)
    if c.tipo not in SECAO_MINIMA:
        raise ValueError(f"Tipo '{c.tipo}' inválido. Use: {', '.join(SECAO_MINIMA)}")

    temp_ref = 20 if c.metodo.upper() == "D" else 30
    temperatura = temp_ref if c.temperatura is None else c.temperatura
    ft = fator_temperatura(temperatura, iso, c.metodo)
    fa = fator_agrupamento(c.circuitos_agrupados, c.arranjo)
    ncc = _condutores_carregados(c.sistema)
    temp_condutor = ISOLACOES[iso]["temp_max"]

    criterios: dict[str, float] = {"seção mínima": SECAO_MINIMA[c.tipo]}

    def primeira(condicao, nome):
        for s in SECOES:
            if condicao(s):
                criterios[nome] = s
                return
        raise ValueError(f"Nenhuma seção até {SECOES[-1]} mm² atende ao critério '{nome}'")

    primeira(
        lambda s: capacidade_conducao(s, c.metodo, iso, ncc) * ft * fa >= c.corrente,
        "capacidade de condução",
    )
    primeira(
        lambda s: queda_tensao_percentual(
            c.corrente, c.comprimento_m, s, c.tensao, c.sistema, c.fp,
            c.reatancia_ohm_km, temp_condutor,
        ) <= c.queda_max_pct,
        "queda de tensão",
    )
    if c.icc_a and c.tempo_curto_s:
        s_min = secao_minima_curto(c.icc_a, c.tempo_curto_s, iso)
        primeira(lambda s: s >= s_min, "curto-circuito")

    criterio, secao = max(criterios.items(), key=lambda kv: kv[1])
    iz = capacidade_conducao(secao, c.metodo, iso, ncc) * ft * fa
    queda = queda_tensao_percentual(
        c.corrente, c.comprimento_m, secao, c.tensao, c.sistema, c.fp,
        c.reatancia_ohm_km, temp_condutor,
    )
    neutro = secao_neutro(secao, c.sistema, c.taxa_terceira_harmonica_pct)
    return Resultado(
        secao, criterio, iz, queda, ft, fa, criterios,
        secao_neutro=neutro, secao_pe=secao_pe(secao),
    )
