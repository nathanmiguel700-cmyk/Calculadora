import pytest
from calculadora import CalculadoraDeDesconto

calc = CalculadoraDeDesconto()

# Teste 1 — Sem desconto
def test_sem_desconto():
    assert calc.calcular(50) == 50

# Teste 2 — Desconto de 10%
def test_desconto_10():
    assert calc.calcular(200) == 180

# Teste 3 — Desconto de 20%
def test_desconto_20():
    assert calc.calcular(600) == 480

# Teste 4 — Cliente VIP
def test_cliente_vip():
    assert calc.calcular(200, vip=True) == 170

# Teste 5 — Valor negativo
def test_valor_negativo():
    with pytest.raises(ValueError):
        calc.calcular(-100) 