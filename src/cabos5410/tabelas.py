"""Tabelas de dados usadas no dimensionamento.

Capacidades de condução de corrente (A) para condutores de COBRE,
temperatura ambiente de referência 30 °C (ar) e 20 °C (solo, método D),
resistividade térmica do solo 2,5 K.m/W.

Os valores seguem a NBR 5410:2004 (Tabelas 36 e 37), equivalentes à
IEC 60364-5-52 (Tabelas B.52.2 a B.52.5).

ATENÇÃO: antes de usar em projeto, confira os valores contra a sua cópia
da norma. Veja docs/VERIFICACAO.md.
"""

from __future__ import annotations

# Seções nominais (mm²) cobertas pelas tabelas.
SECOES: tuple[float, ...] = (
    0.5, 0.75, 1, 1.5, 2.5, 4, 6, 10, 16, 25, 35, 50,
    70, 95, 120, 150, 185, 240, 300,
)

METODOS: tuple[str, ...] = ("A1", "A2", "B1", "B2", "C", "D")

# Ordem das colunas em cada linha:
# A1(2) A1(3) A2(2) A2(3) B1(2) B1(3) B2(2) B2(3) C(2) C(3) D(2) D(3)
# (2) = dois condutores carregados, (3) = três condutores carregados.

_PVC_COBRE = {
    0.5:  (7, 7, 7, 7, 9, 8, 9, 8, 10, 9, 12, 10),
    0.75: (9, 9, 9, 9, 11, 10, 11, 10, 13, 11, 15, 12),
    1:    (11, 10, 11, 10, 14, 12, 13, 12, 15, 14, 18, 15),
    1.5:  (14.5, 13.5, 14, 13, 17.5, 15.5, 16.5, 15, 19.5, 17.5, 22, 18),
    2.5:  (19.5, 18, 18.5, 17.5, 24, 21, 23, 20, 27, 24, 29, 24),
    4:    (26, 24, 25, 23, 32, 28, 30, 27, 36, 32, 38, 31),
    6:    (34, 31, 32, 29, 41, 36, 38, 34, 46, 41, 47, 39),
    10:   (46, 42, 43, 39, 57, 50, 52, 46, 63, 57, 63, 52),
    16:   (61, 56, 57, 52, 76, 68, 69, 62, 85, 76, 81, 67),
    25:   (80, 73, 75, 68, 101, 89, 90, 80, 112, 96, 104, 86),
    35:   (99, 89, 92, 83, 125, 110, 111, 99, 138, 119, 125, 103),
    50:   (119, 108, 110, 99, 151, 134, 133, 118, 168, 144, 148, 122),
    70:   (151, 136, 139, 125, 192, 171, 168, 149, 213, 184, 183, 151),
    95:   (182, 164, 167, 150, 232, 207, 201, 179, 258, 223, 216, 179),
    120:  (210, 188, 192, 172, 269, 239, 232, 206, 299, 259, 246, 203),
    150:  (240, 216, 219, 196, 309, 275, 265, 236, 344, 299, 278, 230),
    185:  (273, 245, 248, 223, 353, 314, 300, 268, 392, 341, 312, 258),
    240:  (321, 286, 291, 261, 415, 370, 351, 313, 461, 403, 361, 297),
    300:  (367, 328, 334, 298, 477, 426, 401, 358, 530, 464, 408, 336),
}

_EPR_XLPE_COBRE = {
    0.5:  (10, 9, 10, 9, 12, 10, 11, 10, 12, 11, 14, 12),
    0.75: (12, 11, 12, 11, 15, 13, 15, 13, 16, 14, 18, 15),
    1:    (15, 13, 14, 13, 18, 16, 17, 15, 19, 17, 21, 17),
    1.5:  (19, 17, 18.5, 16.5, 23, 20, 22, 19.5, 24, 22, 26, 22),
    2.5:  (26, 23, 25, 22, 31, 28, 30, 26, 33, 30, 34, 29),
    4:    (35, 31, 33, 30, 42, 37, 40, 35, 45, 40, 44, 37),
    6:    (45, 40, 42, 38, 54, 48, 51, 44, 58, 52, 56, 46),
    10:   (61, 54, 57, 51, 75, 66, 69, 60, 80, 71, 73, 61),
    16:   (81, 73, 76, 68, 100, 88, 91, 80, 107, 96, 95, 79),
    25:   (106, 95, 99, 89, 133, 117, 119, 105, 138, 119, 121, 101),
    35:   (131, 117, 121, 109, 164, 144, 146, 128, 171, 147, 146, 122),
    50:   (158, 141, 145, 130, 198, 175, 175, 154, 209, 179, 173, 144),
    70:   (200, 179, 183, 164, 253, 222, 221, 194, 269, 229, 213, 178),
    95:   (241, 216, 220, 197, 306, 269, 265, 233, 328, 278, 252, 211),
    120:  (278, 249, 253, 227, 354, 312, 305, 268, 382, 322, 287, 240),
    150:  (318, 285, 290, 259, 393, 342, 334, 300, 441, 371, 324, 271),
    185:  (362, 324, 329, 295, 449, 384, 384, 340, 506, 424, 363, 304),
    240:  (424, 380, 386, 346, 528, 450, 459, 398, 599, 500, 419, 351),
    300:  (486, 435, 442, 396, 603, 514, 532, 455, 693, 576, 474, 396),
}

# Temperatura máxima em serviço contínuo (°C) e constante k para
# verificação de curto-circuito (cobre), por isolação.
ISOLACOES = {
    "PVC": {"temp_max": 70, "k_curto": 115, "tabela": _PVC_COBRE},
    "EPR": {"temp_max": 90, "k_curto": 143, "tabela": _EPR_XLPE_COBRE},
    "XLPE": {"temp_max": 90, "k_curto": 143, "tabela": _EPR_XLPE_COBRE},
}

# Resistência máxima em corrente contínua a 20 °C (ohm/km),
# condutores de cobre classe 2 (NBR NM 280 / IEC 60228).
R20_COBRE = {
    0.5: 36.0, 0.75: 24.5, 1: 18.1, 1.5: 12.1, 2.5: 7.41, 4: 4.61,
    6: 3.08, 10: 1.83, 16: 1.15, 25: 0.727, 35: 0.524, 50: 0.387,
    70: 0.268, 95: 0.193, 120: 0.153, 150: 0.124, 185: 0.0991,
    240: 0.0754, 300: 0.0601,
}

ALFA_COBRE = 0.00393  # coeficiente de temperatura da resistência (1/°C)


def normalizar_isolacao(isolacao: str) -> str:
    chave = isolacao.strip().upper()
    if chave not in ISOLACOES:
        raise ValueError(
            f"Isolação '{isolacao}' não suportada. Use uma de: {', '.join(ISOLACOES)}"
        )
    return chave


def normalizar_metodo(metodo: str) -> str:
    chave = metodo.strip().upper()
    if chave not in METODOS:
        raise ValueError(
            f"Método de instalação '{metodo}' não suportado. Use um de: {', '.join(METODOS)}"
        )
    return chave


def capacidade_conducao(
    secao: float,
    metodo: str,
    isolacao: str = "PVC",
    condutores_carregados: int = 3,
) -> float:
    """Capacidade de condução de corrente tabelada (A), sem fatores de correção."""
    iso = normalizar_isolacao(isolacao)
    met = normalizar_metodo(metodo)
    if condutores_carregados not in (2, 3):
        raise ValueError("condutores_carregados deve ser 2 ou 3")
    tabela = ISOLACOES[iso]["tabela"]
    if secao not in tabela:
        raise ValueError(f"Seção {secao} mm² fora da tabela. Seções: {SECOES}")
    coluna = METODOS.index(met) * 2 + (0 if condutores_carregados == 2 else 1)
    return float(tabela[secao][coluna])
