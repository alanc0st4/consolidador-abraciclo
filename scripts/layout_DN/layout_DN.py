import json
import os
import pandas as pd 
import numpy as np
from pathlib import Path


def layout_DN(layout,txt_file):

    with open(layout, 'r', encoding="utf-8") as f: #abro o arquivo json para fazer a leitura
         layout_DN = json.load(f) #para converter em dicionário

    #cálculo dos índices (slicing)
    data = []
    with open(txt_file,'r',encoding="latin-1") as file:
       for line in file:
          pos = 0 #initial position
          registros = {}
         
          #definindo as colunas (bytes)
          for coluna in layout_DN['colunas']:
              size = coluna['bytes'] #initial position

              #slicing
              valor = line[pos:pos+size].strip()#limpeza de padding com strip()
              registros[coluna['nome']] = valor
              
              #caso o valor seja do tipo numerico
              if coluna['tipo'] == 'numerico':
                 registros[coluna['nome']] = registros[coluna['nome']].astype(int) #valor nulo caso tenha erro
             
              pos +=size
              data.append(registros)
             
    #dataframe

    df_consolidadosDN = pd.DataFrame(data)
    print(df_consolidadosDN.shape)
     #Salvando o arquivo
     #caminhos
    downloads = os.path.join(os.path.expanduser("~"),"Downloads") #encontrar o caminho de Downloads
    folder = "consolidados-abracilo"
    path_folder = os.path.join(downloads,folder) #caminho da pasta onde o arquivo transformado será enviado

    #criando a pasta caso não exista
    os.makedirs(path_folder,exist_ok=True)

    #dados processados são salvos
    path_file = os.path.join(path_folder,"consolidadosDN.csv")
    df_consolidadosDN.dropna(how='all')
    df_consolidadosDN.to_csv(path_file, index=False, encoding="UTF-8")

def main():
    layout_json = r"C:/abraciclo/scripts/layout_DN/abraciclo_DNlayout.json" 
    print(os.path.exists(layout_json)) #caminho do arquivo de layout
    txt_file = Path(os.path.join(os.path.expanduser("~"), "Downloads","Maio","consolidados-abraciclo", "consolidadosDN.txt"))
    layout_DN(layout_json,txt_file)

if __name__=='__main__':
    main()

