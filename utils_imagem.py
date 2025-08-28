import os
from PIL import ImageTk, ImageEnhance, Image


def carregar_imagem_projeto(nome_arquivo):
    caminho_base = r"C:\Users\VEIRANO\PycharmProjects\ModuloTkinter\PlanilhaControleIpojucão\imagensipojucao"
    caminho_completo = os.path.join(caminho_base, nome_arquivo)
    if not os.path.exists(caminho_completo):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_completo}")
    return caminho_completo


def carregar_arquivo_projeto(nome_arquivo, subpasta="imagensipojucao"):
    """
    Retorna o caminho absoluto de uma imagem dentro do projeto.

    Parâmetros:
    - nome_arquivo: str → nome do arquivo da imagem (ex: 'mascote_beijo.png')
    - subpasta: str → subpasta onde a imagem está (default: 'imagensipojucao')

    Retorno:
    - caminho absoluto da imagem, se existir
    - levanta FileNotFoundError se não encontrar
    """
    # Diretório base do projeto (2 níveis acima deste arquivo)
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    caminho_imagem = os.path.join(base_dir, subpasta, nome_arquivo)

    if not os.path.exists(caminho_imagem):
        raise FileNotFoundError(f"Imagem não encontrada: {caminho_imagem}")

    return caminho_imagem

def carregar_imagem_tk(nome_arquivo):
    caminho = carregar_imagem_projeto(nome_arquivo)
    imagem_pil = Image.open(caminho)
    return ImageTk.PhotoImage(imagem_pil)

def fade_in_imagem(label, imagem_pil, duracao_ms=300, passos=10):
    """
    Aplica efeito fade-in progressivamente no Label com uma imagem PIL.
    - label: widget onde a imagem será exibida
    - imagem_pil: imagem PIL já redimensionada
    """
    def animar(passo=0):
        fator = (passo + 1) / passos  # brilho gradual: 0.1 → 1.0
        enhancer = ImageEnhance.Brightness(imagem_pil)
        img_fade = enhancer.enhance(fator)
        img_tk = ImageTk.PhotoImage(img_fade)

        label.img_ref = img_tk  # mantém referência
        label.config(image=img_tk)

        if passo < passos - 1:
            label.after(int(duracao_ms / passos), animar, passo + 1)

    animar()










# from PIL import ImageTk, ImageEnhance
#
#
# def fade_in_imagem(label, imagem_pil, duracao_ms=300, passos=10):
#     """
#     Aplica efeito fade-in progressivamente no Label com uma imagem PIL.
#     - label: widget onde a imagem será exibida
#     - imagem_pil: imagem PIL já redimensionada
#     """
#     def animar(passo=0):
#         fator = (passo + 1) / passos  # brilho gradual: 0.1 → 1.0
#         enhancer = ImageEnhance.Brightness(imagem_pil)
#         img_fade = enhancer.enhance(fator)
#         img_tk = ImageTk.PhotoImage(img_fade)
#
#         label.img_ref = img_tk  # mantém referência
#         label.config(image=img_tk)
#
#         if passo < passos - 1:
#             label.after(int(duracao_ms / passos), animar, passo + 1)
#
#     animar()