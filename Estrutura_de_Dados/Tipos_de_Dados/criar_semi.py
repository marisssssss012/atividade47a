# JSON

import pandas as pd

dados_json = {
    "nome": ["João", "Maria", "Pedro", "Ana", "Lucas"],
    "idade": [25, 30, 22, 28, 35],
    "cidade": ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Salvador", "Curitiba"]
   
}

df_json = pd.DataFrame(dados_json)

df_json.to_json("dadosSemi.json", orient="records", lines=False)