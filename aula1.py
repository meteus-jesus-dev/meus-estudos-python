print("- - - SISTEMA DE VERIFICAÇÃO2026 - - -")
nome=input("digite seu nome aqui:")
ano_nascimento=int(input("em que ano voce nasceu/"))
idade=2026-ano_nascimento
print(f"\nolá {nome} voce tem {idade} anos")
if idade>=18:
    print("acesso LIBERADO! voce ja é veterano nas festas.")
elif idade==18:
    print("Acesso liberado! Bem vindo ao seu primeiro ano de balada.")
else:
    print("acesso NEGADO. volte quando fizer 18 anos.")