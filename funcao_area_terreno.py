#Área do Terreno

def area(largura, comprimento):
 a = largura * comprimento
 print(f"A área de um terreno de {largura}m x {comprimento}m é de {a}m².")


print(" Controle de Terrenos")
print("-" * 20)

l = float(input("LARGURA (m): "))
c = float(input("COMPRIMENTO (m): "))


area(l, c)