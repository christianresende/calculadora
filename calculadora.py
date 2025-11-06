#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Calculadora Simples em Python
Suporta todas as operações matemáticas básicas
"""

import math
import os


def limpar_tela():
    """Limpa a tela do terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')


def mostrar_menu():
    """Mostra o menu de operações de forma compacta"""
    print("\n" + "=" * 50)
    print("  Operações: + | - | * | / | ^ | sqrt | % | sair")
    print("=" * 50)


def mapear_operacao(opcao):
    """
    Mapeia a entrada do usuário para a operação correspondente.
    Aceita tanto números quanto símbolos matemáticos.
    """
    opcao = opcao.strip().lower()
    
    # Mapeamento de símbolos e números para operações
    mapa = {
        # Símbolos
        "+": "soma",
        "-": "subtracao",
        "*": "multiplicacao",
        "x": "multiplicacao",
        "/": "divisao",
        "^": "potencia",
        "**": "potencia",
        "sqrt": "raiz",
        "%": "modulo",
        "sair": "sair",
        "exit": "sair",
        "q": "sair",
        # Números (compatibilidade)
        "1": "soma",
        "2": "subtracao",
        "3": "multiplicacao",
        "4": "divisao",
        "5": "potencia",
        "6": "raiz",
        "7": "modulo",
        "8": "sair"
    }
    
    return mapa.get(opcao, None)


def calcular():
    """Função principal da calculadora"""
    limpar_tela()
    print("=" * 50)
    print("     CALCULADORA SIMPLES")
    print("=" * 50)
    print("\n💡 Dica: Digite diretamente o símbolo da operação!")
    print("   Exemplos: +, -, *, /, ^, sqrt, %, ou sair")
    
    while True:
        try:
            mostrar_menu()
            opcao = input("\nDigite a operação: ").strip()
            
            operacao = mapear_operacao(opcao)
            
            if operacao is None:
                print("❌ Operação inválida! Use: +, -, *, /, ^, sqrt, % ou sair")
                input("Pressione Enter para continuar...")
                continue
            
            if operacao == "sair":
                print("\n✅ Obrigado por usar a calculadora! Até logo!")
                break
            
            if operacao == "raiz":
                num = float(input("Digite o número: "))
                if num < 0:
                    print("❌ Erro: Não é possível calcular raiz quadrada de número negativo!")
                    input("Pressione Enter para continuar...")
                    continue
                resultado = math.sqrt(num)
                print(f"\n✅ sqrt({num}) = {resultado}")
            
            else:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
                
                if operacao == "soma":
                    resultado = num1 + num2
                    print(f"\n✅ {num1} + {num2} = {resultado}")
                
                elif operacao == "subtracao":
                    resultado = num1 - num2
                    print(f"\n✅ {num1} - {num2} = {resultado}")
                
                elif operacao == "multiplicacao":
                    resultado = num1 * num2
                    print(f"\n✅ {num1} × {num2} = {resultado}")
                
                elif operacao == "divisao":
                    if num2 == 0:
                        print("❌ Erro: Divisão por zero não é permitida!")
                        input("Pressione Enter para continuar...")
                        continue
                    resultado = num1 / num2
                    print(f"\n✅ {num1} / {num2} = {resultado}")
                
                elif operacao == "potencia":
                    resultado = num1 ** num2
                    print(f"\n✅ {num1} ^ {num2} = {resultado}")
                
                elif operacao == "modulo":
                    if num2 == 0:
                        print("❌ Erro: Módulo por zero não é permitido!")
                        input("Pressione Enter para continuar...")
                        continue
                    resultado = num1 % num2
                    print(f"\n✅ {num1} % {num2} = {resultado}")
            
            input("\nPressione Enter para continuar...")
        
        except ValueError:
            print("❌ Erro: Por favor, digite apenas números válidos!")
            input("Pressione Enter para continuar...")
        except KeyboardInterrupt:
            print("\n\n⚠️  Operação cancelada pelo usuário. Até logo!")
            break
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")
            input("Pressione Enter para continuar...")


if __name__ == "__main__":
    calcular()
