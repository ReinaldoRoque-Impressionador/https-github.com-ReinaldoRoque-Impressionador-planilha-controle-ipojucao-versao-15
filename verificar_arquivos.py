import os

# Caminhos base
CAMINHO_IMAGENS = r"C:\Users\VEIRANO\PycharmProjects\ModuloTkinter\PlanilhaControleIpojucão\imagensipojucao"
CAMINHO_SONS = r"C:\Users\VEIRANO\PycharmProjects\ModuloTkinter\PlanilhaControleIpojucão\sonsipojucao"

# Arquivos esperados
arquivos_imagem = [
    "logo_ipojucao.png",
    "mascote_coracao.png",
    "mascote_beijo.png"
]

arquivos_som = [
    "splash.mp3"
]

def verificar_arquivos(pasta, lista):
    for nome in lista:
        caminho = os.path.join(pasta, nome)
        if os.path.isfile(caminho):
            print(f"✅ Arquivo encontrado: {nome}")
        else:
            print(f"❌ Arquivo ausente: {nome}")
            print(f"   ➤ Caminho testado: {caminho}")

# Executar diagnóstico
print("🔍 Verificando imagens:")
verificar_arquivos(CAMINHO_IMAGENS, arquivos_imagem)

print("\n🔊 Verificando sons:")
verificar_arquivos(CAMINHO_SONS, arquivos_som)