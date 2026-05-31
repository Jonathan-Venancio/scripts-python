import os
from tkinter import filedialog

# 1 - Pedir o nome da série
nome_serie = input("Digite o nome da série: ")

# 2 - Pedir a temporada
temporada = int(input("Digite o número da temporada: "))

# 3 - pedir o local dos arquivos
#caminho = filedialog.askdirectory(initialdir=os.path.expanduser("~/Downloads"))
caminho = filedialog.askdirectory(initialdir=os.path.expanduser("/media/jonathan/500GB/Arrumar bzz"))
# 4 - Perguntar se deseja manter o texto que ja existe no arquivo
manter_texto = input("Deseja manter o texto que ja existe no arquivo? (s/n): ")

# 5 - percorrer e renomear todos os arquivos da pasta
if manter_texto.lower() == "s":
    # para manter o nome do arquivo
    arquivos = sorted(os.listdir(caminho))
    i = 1
    for arquivo in arquivos:
        nome, extensao = os.path.splitext(arquivo)
        novo_nome = f"{nome_serie} S{temporada:02d}E{i:02d} - {nome}{extensao}"
        caminho_antigo = os.path.join(caminho, arquivo)
        caminho_novo = os.path.join(caminho, novo_nome)
        os.rename(caminho_antigo, caminho_novo)
        print(novo_nome)
        print(i)
        i += 1

else:
    # para substituir o nome do arquivo
    arquivos = sorted(os.listdir(caminho))
    i = 1
    for arquivo in arquivos:
        nome, extensao = os.path.splitext(arquivo)
        novo_nome = f"{nome_serie} S{temporada:02d}E{i:02d}{extensao}"
        caminho_antigo = os.path.join(caminho, arquivo)
        caminho_novo = os.path.join(caminho, novo_nome)
        os.rename(caminho_antigo, caminho_novo)
        print(novo_nome)
        print(i)
        i += 1
