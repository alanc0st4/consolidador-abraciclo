from pathlib import Path
import shutil
import os

path = Path(os.path.join(os.path.expanduser("~"), "Downloads", "Maio")) #caminho da pasta em downloads

def group_files(path): #separar os arquivos em grupos DN e DT
    group_DN = []
    group_DT = []

    all_files = Path.iterdir(path)
    for file in all_files: #mudar a extensão dos arquivos para .txt
        #file.rename(file.name + ".txt")
        old_path = os.path.join(path,file) #path + "file"
        file_txt = str(file) + ".txt" #adiciona a extensão '.txt'
        new_path = os.path.join(path, file_txt) #path + "file.txt"
        os.rename(old_path, new_path) 
        
    #separando os grupos
    group_DN = list(Path(path).glob("*DN*")) 
    group_DT = list(Path(path).glob("*DT*"))
    return group_DN, group_DT

def mergeDN(files_DN,mergedDN): #concatenar arquivos_DN
    path_DN = Path(path) / mergedDN
    with open(path_DN, 'w') as outfile:
        for file in files_DN:
            with open(file) as infile:
                outfile.write(infile.read() + "\n")
  
def mergeDT(files_DT,mergedDT): #concatenar os arquivos DT
    path_DT = Path(path) / mergedDT
    with open(path_DT, 'w') as outfile:
        for file in files_DT:
            with open(file) as infile:
                outfile.write(infile.read() + "\n")

def move_merged_files(path, merged_files): #mover os arquivos concatenados em uma pasta chamada "consolidados-abraciclo"
    folder_path = Path(path) / "consolidados-abraciclo"
    folder_path.mkdir(exist_ok=True)   
    for file in merged_files:
        src = path / file
        dst = folder_path / file
        shutil.move(str(src),str(dst))

def main(): 
    files_DN, files_DT = group_files(path) #variáveis de arquivosDN e arquivos DT que recebem os arquivos já separados por DN e DT
    mergeDN(files_DN,"consolidadosDN.txt")
    mergeDT(files_DT,"consolidadosDT.txt")
    move_merged_files(path,["consolidadosDN.txt","consolidadosDT.txt"])
   
if __name__=="__main__":
   main()