#  Project Structure:

MONOPOLY-CHALLENGE/
├── app/
│   ├── __init__.py
│   ├── models/
│   │   ├── player.py           # classe jogador e seus metodos/comportamentos
│   │   ├── property.py         # classe das propriedades
│   │   └── game_board.py       # tabuleiro
│   ├── core/
│   │   ├── game.py             # contem o jogo em si
│   │   └── simulator.py        # classe com os metodos que irão de fato simular o jogo
│   ├── api/
│   │   └── routes.py           # contem as rotas (implementei somente uma, mas poderiam ser rotas variadas)
│   ├── tests/
│   │   └── test_simulator.py   # contem os testes do simulator
├── main.py                     # ponto de entrada do projeto
├── requirements.txt            # arquivo com as libs utilizadas
└── COMMENTS.md                 # documentacao (este arquivo - o nome "padrao" seria "README.md", alterado para adequar ao escopo)


# How to Run the Monopoly Simulator
## 01.1 - Certifique-se de ter os seguintes itens instalados:
- Python 3.10+
- Poetry

## 01.2 Instale as dependencias do arquivo de requirements
pip install -r requirements.txt

## 02 -  Instale as dependências com o Poetry
poetry install

## 03 - ative o ambiente virtual
poetry shell

## 04 execute o fastAPI
uvicorn app.main:app --reload

## 05 Teste o endpoint
Caso prefira testar via navegador, abra o endereço:
    http://127.0.0.1:8000/simular
Se preferir usar via ferramenta (como postman), utilize o comando abaixo:
    GET http://127.0.0.1:8000/simular

O retorno será nesse formato
    {
    "vencedor": "cauteloso",
    "jogadores": ["cauteloso", "aleatorio", "exigente", "impulsivo"]
    }

## 06 Caso prefira o pytest *
### 06.1 - Abra sua ide (vscode/visual studio/pycharm/etc) ou o CMD na pasta onde está o main.py
### 06.2 - execute o comand "pytest" (sem as aspas)
    Aqui, o proprio pytest procurara os arquivos com o prefixo "test_"

* o pytest esta incluso no requirements.txt


# Info adicional
Enqto desenvolvia, inclui alguns prints na simulacao,contudo, o terminal ficou muito poluido, por isso, optei pelo desligamento dessas instrucoes;
Num projeto real, uma opcao seria criar um despejo em um txt ou banco de dados conectados (como um sqlite por exemplo), visando ter acesso as jornadas percorrida no processamento






