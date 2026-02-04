#SWITCH CASE
#VARIAVEL = CAIXANHA COM O NOME QUE GUARDA UM VALOR
 

print("===BEM VINDO A CALCULADORA DO SENAC.SP===")

primeiro_numero = float(input("digite o primeiro numero: "))
segundo_numero = float(input("digite o segundo numero: "))
operador = input("digite o operador (+, -, / ou *): ")


match operador:
    case "+":
        print("O resultado é:", primeiro_numero + segundo_numero )

    case "-":
        print("O resultado é:", primeiro_numero - segundo_numero )

    case "*":
        print("O resultado é:", primeiro_numero * segundo_numero )
    
    case "/":
        if segundo_numero == 0:
            
            print("invalido")
             
        else:

         print("O resultado é:", primeiro_numero / segundo_numero ) 
    
    case _:
        print ("operação invalidade")


       