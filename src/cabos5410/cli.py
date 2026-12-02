"""Linha de comando: cabos5410 --corrente 80 --comprimento 60 --tensao 380 ..."""

from __future__ import annotations

import argparse
import sys

from .dimensionamento import Circuito, dimensionar


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="cabos5410",
        description="Dimensiona condutores de cobre de baixa tensão conforme a NBR 5410.",
    )
    p.add_argument("--corrente", type=float, required=True, help="corrente de projeto Ib (A)")
    p.add_argument("--comprimento", type=float, required=True, help="comprimento do circuito (m)")
    p.add_argument("--tensao", type=float, required=True, help="tensão de linha ou do circuito (V)")
    p.add_argument("--sistema", default="tri", choices=["tri", "bi", "mono"])
    p.add_argument("--metodo", default="B1", help="método de instalação: A1, A2, B1, B2, C, D")
    p.add_argument("--isolacao", default="PVC", help="PVC, EPR ou XLPE")
    p.add_argument("--temperatura", type=float, help="temperatura ambiente ou do solo (°C)")
    p.add_argument("--agrupados", type=int, default=1, help="número de circuitos agrupados")
    p.add_argument("--paralelo", type=int, default=1, help="condutores em paralelo por fase")
    p.add_argument("--arranjo", default="feixe", choices=["feixe", "camada_parede"])
    p.add_argument("--fp", type=float, default=0.92, help="fator de potência")
    p.add_argument("--queda-max", type=float, default=4.0, help="queda de tensão máxima (%%)")
    p.add_argument("--tipo", default="forca", choices=["forca", "iluminacao", "sinalizacao"])
    p.add_argument("--icc", type=float, help="corrente de curto presumida (A)")
    p.add_argument("--harmonica", type=float, default=0.0, help="taxa de 3ª harmônica (%%) para o neutro")
    p.add_argument("--tempo-curto", type=float, help="tempo de atuação da proteção (s)")
    a = p.parse_args(argv)

    try:
        r = dimensionar(Circuito(
            corrente=a.corrente, comprimento_m=a.comprimento, tensao=a.tensao,
            sistema=a.sistema, metodo=a.metodo, isolacao=a.isolacao,
            temperatura=a.temperatura, circuitos_agrupados=a.agrupados,
            arranjo=a.arranjo, condutores_por_fase=a.paralelo, fp=a.fp, queda_max_pct=a.queda_max, tipo=a.tipo,
            icc_a=a.icc, tempo_curto_s=a.tempo_curto,
            taxa_terceira_harmonica_pct=a.harmonica,
        ))
    except ValueError as e:
        print(f"Erro: {e}", file=sys.stderr)
        return 1
    print(r.resumo())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
