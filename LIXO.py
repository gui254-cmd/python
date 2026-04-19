
# SISTEMA DE RECOMENDAÇÃO
# Parte 5 - Guilherme
pontos_coleta = [
    {
        "nome": "Instituto Descarte Correto",
        "bairro": "Parque 10",
        "tipos": ["celular", "computador", "bateria", "cabos"]
    },
    {
        "nome": "WLE Reciclagem Eletrônica",
        "bairro": "Armando Mendes",
        "tipos": ["celular", "computador", "monitor"]
    },
    {
        "nome": "ELGE Reciclagem",
        "bairro": "Armando Mendes",
        "tipos": ["placas", "componentes", "computador"]
    },
    {
        "nome": "Rio Limpo",
        "bairro": "Distrito Industrial",
        "tipos": ["celular", "bateria", "monitor", "cabos"]
    },
    {
        "nome": "PEV Adrianópolis",
        "bairro": "Adrianópolis",
        "tipos": ["celular", "cabos"]
    },
    {
        "nome": "PEV Parque Dez",
        "bairro": "Parque 10",
        "tipos": ["celular", "cabos"]
    },
    {
        "nome": "DRIVETHRU AMBIENTAL",
        "bairro": "Efigênio Salles",
        "tipos": ["celular", "computador", "bateria", "monitor", "cabos"]
    }
]
def recomendarponto(tipolixo, bairrousuario):
    melhoresopcoes = []
    opcoessecundarias = []
    for ponto in pontos_coleta:
        if tipolixo.lower() in ponto["tipos"]:
            if bairrousuario.lower() == ponto["bairro"].lower():
                melhoresopcoes.append(ponto)
            else:
                opcoessecundarias.append(ponto)   
    if melhoresopcoes:
        return melhoresopcoes
    else:
        return opcoessecundarias
tipo = input("Digite o tipo de lixo (ex: celular, bateria, computador): ")
bairro = input("Digite seu bairro: ")

resultado = recomendarponto(tipo, bairro)

if resultado:
    print("\n Melhores pontos para descarte:\n")
    for ponto in resultado:
        print(f" {ponto['nome']} - {ponto['bairro']}")
else:
    print("\n Nenhum ponto encontrado para esse tipo de lixo.")