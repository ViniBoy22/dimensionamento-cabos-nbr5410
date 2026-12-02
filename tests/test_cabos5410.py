import math

import pytest

from cabos5410 import (
    Circuito,
    capacidade_conducao,
    dimensionar,
    fator_agrupamento,
    fator_temperatura,
    queda_tensao_percentual,
    secao_minima_curto,
    verifica_sobrecarga,
)
from cabos5410.cli import main
from cabos5410.tabelas import ISOLACOES, SECOES


# --- tabelas -----------------------------------------------------------------

def test_capacidade_pvc_b1_tres_condutores():
    assert capacidade_conducao(2.5, "B1", "PVC", 3) == 21
    assert capacidade_conducao(16, "B1", "PVC", 3) == 68


def test_capacidade_xlpe_c_dois_condutores():
    assert capacidade_conducao(10, "C", "XLPE", 2) == 80


def test_tabelas_crescem_com_a_secao():
    for iso in ISOLACOES.values():
        tabela = iso["tabela"]
        for col in range(12):
            valores = [tabela[s][col] for s in SECOES]
            assert valores == sorted(valores), f"coluna {col} não é crescente"


def test_xlpe_sempre_maior_que_pvc():
    for s in SECOES:
        for metodo in ("A1", "A2", "B1", "B2", "C", "D"):
            for n in (2, 3):
                assert capacidade_conducao(s, metodo, "XLPE", n) > capacidade_conducao(s, metodo, "PVC", n)


def test_entradas_invalidas():
    with pytest.raises(ValueError):
        capacidade_conducao(3, "B1")
    with pytest.raises(ValueError):
        capacidade_conducao(2.5, "Z9")
    with pytest.raises(ValueError):
        capacidade_conducao(2.5, "B1", "borracha")


# --- fatores -----------------------------------------------------------------

@pytest.mark.parametrize(
    "temp,iso,esperado",
    [(30, "PVC", 1.00), (40, "PVC", 0.87), (50, "PVC", 0.71), (20, "PVC", 1.12),
     (40, "XLPE", 0.91), (45, "EPR", 0.87), (60, "XLPE", 0.71)],
)
def test_fator_temperatura_ar(temp, iso, esperado):
    assert fator_temperatura(temp, iso, "B1") == esperado


def test_fator_temperatura_solo():
    assert fator_temperatura(20, "PVC", "D") == 1.00
    assert fator_temperatura(30, "PVC", "D") == 0.89


def test_fator_agrupamento():
    assert fator_agrupamento(1) == 1.00
    assert fator_agrupamento(3) == 0.70
    assert fator_agrupamento(25) == 0.38
    assert fator_agrupamento(2, "camada_parede") == 0.85
    assert fator_agrupamento(12, "camada_parede") == 0.70


# --- elétrica ----------------------------------------------------------------

def test_queda_tensao_trifasica():
    # 50 A, 100 m, 10 mm², 380 V, fp 1 → √3·50·0,1·R70 / 380
    r70 = 1.83 * (1 + 0.00393 * 50)
    esperado = 100 * math.sqrt(3) * 50 * 0.1 * r70 / 380
    assert queda_tensao_percentual(50, 100, 10, 380, "tri", fp=1.0) == pytest.approx(esperado)


def test_sobrecarga():
    assert verifica_sobrecarga(ib=28, in_=32, iz=36)
    assert not verifica_sobrecarga(ib=28, in_=40, iz=36)


def test_curto_circuito():
    assert secao_minima_curto(5000, 0.1, "PVC") == pytest.approx(5000 * math.sqrt(0.1) / 115)


# --- dimensionamento ---------------------------------------------------------

def test_dimensionamento_por_capacidade():
    r = dimensionar(Circuito(corrente=60, comprimento_m=10, tensao=380, metodo="B1"))
    assert r.secao == 16
    assert r.criterio == "capacidade de condução"
    assert r.iz >= 60


def test_dimensionamento_por_queda_de_tensao():
    r = dimensionar(Circuito(corrente=20, comprimento_m=200, tensao=220, sistema="mono"))
    assert r.criterio == "queda de tensão"
    assert r.queda_pct <= 4.0


def test_dimensionamento_secao_minima_iluminacao():
    r = dimensionar(Circuito(corrente=2, comprimento_m=5, tensao=220, sistema="mono", tipo="iluminacao"))
    assert r.secao == 1.5


def test_dimensionamento_com_fatores():
    sem = dimensionar(Circuito(corrente=60, comprimento_m=10, tensao=380))
    com = dimensionar(Circuito(corrente=60, comprimento_m=10, tensao=380,
                               temperatura=45, circuitos_agrupados=4))
    assert com.secao > sem.secao


def test_cli(capsys):
    assert main(["--corrente", "60", "--comprimento", "10", "--tensao", "380"]) == 0
    assert "16 mm²" in capsys.readouterr().out


# --- neutro e PE --------------------------------------------------------------

from cabos5410 import secao_neutro, secao_pe


@pytest.mark.parametrize("fase,pe", [(2.5, 2.5), (16, 16), (25, 16), (35, 16), (50, 25), (185, 95), (300, 150)])
def test_secao_pe(fase, pe):
    assert secao_pe(fase) == pe


def test_neutro_igual_a_fase_ate_25():
    assert secao_neutro(25, "tri") == 25
    assert secao_neutro(95, "mono") == 95


def test_neutro_reduzido():
    assert secao_neutro(95, "tri") == 50
    assert secao_neutro(95, "tri", taxa_terceira_harmonica_pct=20) == 95
    assert secao_neutro(95, "tri", neutro_protegido=False) == 95


def test_neutro_harmonica_alta():
    with pytest.raises(ValueError):
        secao_neutro(95, "tri", taxa_terceira_harmonica_pct=40)


def test_resultado_inclui_neutro_e_pe():
    r = dimensionar(Circuito(corrente=200, comprimento_m=30, tensao=380, metodo="C", isolacao="XLPE"))
    assert r.secao == 70
    assert r.secao_neutro == 35
    assert r.secao_pe == 35


# --- condutores em paralelo -----------------------------------------------------

def test_paralelo_reduz_secao_por_condutor():
    um = dimensionar(Circuito(corrente=400, comprimento_m=40, tensao=380, metodo="C", isolacao="XLPE"))
    dois = dimensionar(Circuito(corrente=400, comprimento_m=40, tensao=380, metodo="C",
                                isolacao="XLPE", condutores_por_fase=2))
    assert dois.secao < um.secao
    assert dois.iz >= 400
    assert dois.fator_agrupamento == fator_agrupamento(2)


def test_paralelo_no_resumo():
    r = dimensionar(Circuito(corrente=400, comprimento_m=40, tensao=380, metodo="C",
                             isolacao="XLPE", condutores_por_fase=2))
    assert "2 x" in r.resumo()


def test_paralelo_invalido():
    with pytest.raises(ValueError):
        dimensionar(Circuito(corrente=100, comprimento_m=10, tensao=380, condutores_por_fase=0))
