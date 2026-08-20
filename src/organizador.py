from pathlib import Path
import shutil

pasta = Path("C:/Users/erick/Downloads")

# fazer lista separando cada tipo

tipos = {
    "Videos": [".mp3", ".mp4", ".gif"],
    "Imagens": [".png", ".jpeg", ".webp", "jpg", ".tiff"],
    "Programas": [".exe", ".msi"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"]
}

for arquivo in pasta.iterdir():
    tipo_arquivo = arquivo.suffix

    if not arquivo.is_file():
        continue

    if tipo_arquivo in tipos["Videos"]:
        pasta_musicas = pasta / "Músicas"
        pasta_musicas.mkdir(exist_ok=True) # analisar se existe a pasta
        shutil.move(arquivo, pasta_musicas / arquivo.name)

    elif tipo_arquivo in tipos["Documentos"]:
        pasta_docs = pasta / "Documentos"
        pasta_docs.mkdir(exist_ok=True)
        shutil.move(arquivo, pasta_docs / arquivo.name)

    elif tipo_arquivo in tipos["Imagens"]:
        pasta_imagens = pasta / "Imagens"
        pasta_imagens.mkdir(exist_ok=True)
        shutil.move(arquivo, pasta_imagens / arquivo.name)

    elif tipo_arquivo in tipos["Programas"]:
        pasta_prog = pasta / "Programas"
        pasta_prog.mkdir(exist_ok=True)
        shutil.move(arquivo, pasta_prog / arquivo.name)

    else:
        pasta_resto = pasta / "Diversos"
        pasta_resto.mkdir(exist_ok=True)
        shutil.move(arquivo, pasta_resto / arquivo.name)