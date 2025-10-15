# Em um sistema de vendas, o cliente deve receber 10% de desconto se for cadastrado como “VIP”. Caso contrário, se o valor da compra for maior que R$ 500, receba 5% de desconto. Em outros casos, não há desconto.
cadastro = input("Você é um usuário comum, ou VIP?: ")
if cadastro == "VIP":
    print("Você receberá 10% de desconto na sua compra")
valor = float(input("Digite o valor da compra: "))
if valor >= 500.00 and cadastro == "usuário comum":
    print("Compra efetuada com sucesso com 5% de desconto")

elif cadastro == "VIP":
    print("Compra efetuada com sucesso com 10% de desconto")
else:
    print("Compra efetuada com sucesso")


