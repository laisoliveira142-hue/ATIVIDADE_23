# Solicite ao usuário que escolha um método de pagamento: "pix", "cartão" ou "dinheiro". Mostre uma mensagem diferente para cada opção, como “Pagamento instantâneo via Pix” ou “Pagamento processado no cartão.”
pagamento= input("Inisra a forma de pagamento:")
if pagamento == ("pix"):
    print ("pagamento via pix confirmado")
elif pagamento == ("cartão"):
    print ("Pagamento via cartão confirmado")
elif pagamento == ("dinheiro"):  
    print ("Pagamento via dinheiro confirmado")