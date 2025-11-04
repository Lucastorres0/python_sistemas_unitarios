import mod_inputs
import finaliza_programa
import letreiro
import config
import pyfiglet

def mensagem():
    config.limpa_tela()
    print(letreiro.banner_pagga("CALCULADORA"))

def recebe_campo1():
    num1 = mod_inputs.inp_float("Digite o primeiro número: ")
    return num1

def recebe_campo2():
    num2 = mod_inputs.inp_float("Digite o segundo número: ")
    return num2

def recebe_operacao():
    opc = mod_inputs.inp_str_oper("Digite uma operação: ")
    return opc

def processa_calculo(num1, num2, opc):
    if opc == "x" or opc == "X":
        resultado = num1 * num2
    elif opc == "/":
        if num2 == 0:
            print("Erro: Não é possível divisão com 0")
            return None
        resultado = num1 / num2
    elif opc == "+":
        resultado = num1 + num2
    elif opc == "-":
        resultado = num1 - num2
    elif opc == "%":
        resultado = (num1 / 100) * num2
    else:
        resultado = "Operação inválida."
    return resultado

def exibe_resultado(resultado, num1, opc, num2):
    config.limpa_tela()
    print(letreiro.banner_pagga("RESULTADO"))
    print(num1, opc, num2,"=", "\033[1;32m", resultado, "\033[0m")

def main():
    sair_programa = True
    while sair_programa:
        mensagem()
        num1 = recebe_campo1()
        num2 = recebe_campo2()
        opc = recebe_operacao()
        resultado = processa_calculo(num1, num2, opc)
        exibe_resultado(resultado, num1, opc, num2)
        sair_programa = finaliza_programa.finaliza_programa("Digite S (Voltar para o MENU) ou N (Novo Cálculo): ")


if __name__ == "__main__":
    main()


