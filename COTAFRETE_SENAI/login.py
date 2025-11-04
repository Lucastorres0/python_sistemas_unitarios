import mod_inputs
import config
import letreiro

def msg_login():
    config.limpa_tela()
    print("BEM VINDO AO SISTEMA")
    print(letreiro.banner_pagga("COTA FRETE"))

def recebe_usuario():
    return mod_inputs.inp_str("Cadastre seu usuário: ")

def recebe_senha():
    return mod_inputs.inp_str("Cadastre sua senha: ")

def valida_usuario(usuario_cadastrado, senha_cadastrada):
    usuario = mod_inputs.inp_str("Digite seu usuário: ")
    senha = mod_inputs.inp_str("Digite sua senha: ")

    if usuario == usuario_cadastrado and senha == senha_cadastrada:
        print("Login efetuado com sucesso!")
        return True
    else:
        msg_login()
        print("Usuário ou senha incorretos... Por favor, tente novamente!")
        return False

def main():
    msg_login()
    print("-------- CADASTRO --------")
    usuario_cadastrado = recebe_usuario()
    senha_cadastrada = recebe_senha()

    msg_login()
    print("---------- LOGIN ----------")

    while True:
        if valida_usuario(usuario_cadastrado, senha_cadastrada):
            return True