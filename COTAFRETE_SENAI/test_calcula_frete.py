import cota_frete

def test_tabela_distancia_1():
    destino = 1
    distancia = cota_frete.tabela_distancia(destino)
    assert distancia == 102

def test_tabela_distancia_2():
    destino = 2
    distancia = cota_frete.tabela_distancia(destino)
    assert distancia == 112

def test_tabela_distancia_3():
    destino = 3
    distancia = cota_frete.tabela_distancia(destino)
    assert distancia == 98

def test_tabela_distancia_4():
    destino = 4
    distancia = cota_frete.tabela_distancia(destino)
    assert distancia == 2922

def test_tabela_distancia_5():
    destino = 5
    distancia = cota_frete.tabela_distancia(destino)
    assert distancia == 6294

# ----------------------------------------

# def test_embalagem_fator1():
#     embalagem = 1
#     fator = cota_frete.calcula_frete(embalagem)
#     assert fator == 0.26

# def test_embalagem_fator2():
#     embalagem = 2
#     fator = cota_frete.calcula_frete(embalagem)
#     assert fator == 0.37

# def test_embalagem_fator1():
#     cota_frete.calcula_frete(1) == 0.26

# def test_embalagem_fator2():
#     cota_frete.calcula_frete(2) == 0.37

# ----------------------------------------

def test_calcula_frete_embalagem_1_destino_1():
    valor = cota_frete.calcula_frete(1, 1, 1, 2, 3, 4)
    esperado = ((1*2*3*4)*(1+0.26)) * (1+(102*9.8))
    assert valor == esperado

def test_calcula_frete_embalagem_1_destino_2():
    valor = cota_frete.calcula_frete(2, 1, 1, 2, 3, 4)
    esperado = ((1*2*3*4)*(1+0.26)) * (1+(112*9.8))
    assert valor == esperado

def test_calcula_frete_embalagem_1_destino_3():
    valor = cota_frete.calcula_frete(3, 1, 1, 2, 3, 4)
    esperado = ((1*2*3*4)*(1+0.26)) * (1+(98*9.8))
    assert valor == esperado

def test_calcula_frete_embalagem_1_destino_4():
    valor = cota_frete.calcula_frete(4, 1, 1, 2, 3, 4)
    esperado = ((1*2*3*4)*(1+0.26)) * (1+(2922*9.8))
    assert valor == esperado

def test_calcula_frete_embalagem_1_destino_5():
    valor = cota_frete.calcula_frete(5, 1, 1, 2, 3, 4)
    esperado = ((1*2*3*4)*(1+0.26)) * (1+(6294*9.8))
    assert valor == esperado

# ----------------------------------------

def test_calcula_frete_embalagem_2_destino_1():
    valor = cota_frete.calcula_frete(1, 2, 1, 2, 3, 4)
    esperado = ((1*2*3*4)*(1+0.37)) * (1+(102*9.8))
    assert valor == esperado

def test_calcula_frete_embalagem_2_destino_2():
    valor = cota_frete.calcula_frete(2, 2, 1, 2, 3, 4)
    esperado = ((1*2*3*4)*(1+0.37)) * (1+(112*9.8))
    assert valor == esperado

def test_calcula_frete_embalagem_2_destino_3():
    valor = cota_frete.calcula_frete(3, 2, 1, 2, 3, 4)
    esperado = ((1*2*3*4)*(1+0.37)) * (1+(98*9.8))
    assert valor == esperado

def test_calcula_frete_embalagem_2_destino_4():
    valor = cota_frete.calcula_frete(4, 2, 1, 2, 3, 4)
    esperado = ((1*2*3*4)*(1+0.37)) * (1+(2922*9.8))
    assert valor == esperado

def test_calcula_frete_embalagem_2_destino_5():
    valor = cota_frete.calcula_frete(5, 2, 1, 2, 3, 4)
    esperado = ((1*2*3*4)*(1+0.37)) * (1+(6294*9.8))
    assert valor == esperado