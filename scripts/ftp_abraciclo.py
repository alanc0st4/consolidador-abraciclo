import os
from ftplib import FTP
from dotenv import load_dotenv

load_dotenv() #carregar o arquivo env

def download_files():
    local_path = os.path.join(os.path.expanduser("~"), "Downloads", "Marco") #caminho da pasta com os dados

    if not os.path.exists(local_path): #cria caso não exista
       os.makedirs(local_path, exist_ok=True)

    ftp = FTP(os.getenv("FTP_HOST")) #acessa o host e faz login
    ftp.login( 
    user = os.getenv("FTP_USER"),
    passwd= os.getenv("FTP_PWD")
    )

    #print(ftp.nlst()) 

    ftp.cwd(os.getenv("FTP_FOLDER")) #acessa a pasta de 2026 (diretório atual)
    ftp.cwd(os.getenv("FTP_SUB")) #acessa a pasta do mês

    #print(ftp.nlst())
    print(len(ftp.nlst()))
    print(os.getcwd())
    print(local_path)
    
    for file in ftp.nlst(): #para cada arquivo no FTP_SUB ele faz a escrita binária no arquivo salvando a integridade dos dados
        path = os.path.join(local_path,file)

        with open(path, 'wb') as f:
            ftp.retrbinary(f'RETR {file}', f.write)
    

def main():
    download_files()

if __name__ == "__main__":
    main()