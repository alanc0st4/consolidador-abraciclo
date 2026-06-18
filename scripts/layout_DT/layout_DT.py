import json
import os
import pandas as pd 
from pathlib import Path

def layout_DT(layout,txt_file):
    
   with open(layout, 'r', encoding="utf-8") as f: #abro o arquivo json para fazer a leitura
      layout_DT = json.load(f) 

   #cálculo dos índices (slicing)
   data = []
   with open(txt_file,'r',encoding="ISO-8859-1") as file:
      for line in file:
          pos = 0 #initial position
          registros = {}
         
         #definindo as colunas (bytes)
          for coluna in layout_DT['colunas']:
             size = coluna['bytes'] #8
             #slicing
             registros[coluna['nome']] = line[pos:pos+size].strip() #limpeza de padding com strip()

             #caso o valor seja do tipo numerico
             if coluna['tipo'] == 'int32':
               try: 
                  value = line[pos:pos+size].strip()
                  registros[coluna['nome']] = int(value) 
               except ValueError:
                  registros[coluna['nome']] = None #valor nulo caso tenha erro
             
    
             pos += size
                 
             data.append(registros)
     
   df_consolidadosDT = pd.DataFrame(data)
   print(df_consolidadosDT.head())
   #evita o erro de float na tabela "Numero da tabela"
   #if df_consolidadosDT['Número da Tabela']:
   #  df_consolidadosDT['Número da Tabela'] = df_consolidadosDT['Número da Tabela'].astype(int)
   
   
      

   #Salvando o arquivo  
   #caminhos
   downloads = os.path.join(os.path.expanduser("~"),"Downloads") #encontrar o caminho de Downloads
   folder = "consolidados-abracilo"
   path_folder = os.path.join(downloads,folder) #caminho da pasta onde o arquivo transformado será enviado

   #criando a pasta caso não exista
   os.makedirs(path_folder,exist_ok=True)

   #dados processados são salvos
   path_file = os.path.join(path_folder,"consolidadosDT.csv")
   df_consolidadosDT.dropna(how='all') 
   df_consolidadosDT.to_csv(path_file, index=False, encoding="ISO-8859-1")

def main():
   layout_json = r"C:/abraciclo/scripts/layout_DT/abraciclo_DTlayout.json" #caminho do arquivo de layout
   txt_file = Path(os.path.join(os.path.expanduser("~"), "Downloads","Maio","consolidados-abraciclo", "consolidadosDT.txt"))
   print(os.path.exists(layout_json))
   layout_DT(layout_json,txt_file)

if __name__=='__main__':
   main()