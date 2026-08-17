"""
def exibir_dados(nome: str, idade: int, altura: float) -> None:
    print(f'{nome} tem {idade} anos e {altura} de altura')

exibir_dados('augusto', 18, '1,98')
"""
"""
def calcular_media(matematica, fisica, quimica):
    media = (matematica+fisica+quimica)/3
    print(f'media: {media}')

calcular_media(6, 9,10)
#matematica 6
#fisica 9
#quimica 10
"""
"""
# a funçao esta sendo definida e o valor 1000 esta sendo associado ao parametro
def minha_funcao(parametro=1000):
    print(parametro)

minha_funcao()
minha_funcao(500)
"""
def calcular_media(matematica:float=0, fisica:float=0, quimica:float=0):
    """
    recebe três notas e calcula a média aritmetica
    caso a nota nao seja informada,sera assumida o valor zero
    """
    media = (matematica + fisica + quimica) /3
    print(f'media: {media}')

calcular_media(quimica=10)