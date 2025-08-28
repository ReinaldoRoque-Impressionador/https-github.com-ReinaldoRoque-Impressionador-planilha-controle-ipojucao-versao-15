# import tkinter as tk
# from PIL import Image, ImageTk
# from playsound import playsound
# import threading
# import os
# from modulos.recursos.utils_imagem import carregar_arquivo_projeto
# from modulos.recursos.utils_imagem import carregar_imagem_projeto
#
#
# # # Função para carregar imagem com caminho relativo
# # def carregar_imagem_projeto(nome_arquivo, subpasta="imagens"):
# #     caminho_base = os.path.dirname(__file__)
# #     return os.path.join(caminho_base, subpasta, nome_arquivo)
#
# # Função para tocar som em paralelo
# def tocar_som():
#     caminho_som = carregar_arquivo_projeto("clair_de_lune_prelude.mp3", subpasta="sons")
#     if os.path.exists(caminho_som):
#         threading.Thread(target=playsound, args=(caminho_som,), daemon=True).start()
#     else:
#         print("Som não encontrado:", caminho_som)
#
# # Alternância entre mascotes
# def alternar_mascote():
#     atual = label_img.cget("image")
#     novo = img_beijo if atual == str(img_coracao) else img_coracao
#     label_img.configure(image=novo)
#     splash.after(1000, alternar_mascote)
#
# # Janela principal
# splash = tk.Tk()
# splash.title("Splash Screen")
# splash.configure(bg="black")
# splash.geometry("600x400")
# splash.resizable(False, False)
#
# # Layout centralizado
# splash.grid_rowconfigure(0, weight=1)
# splash.grid_columnconfigure(0, weight=1)
#
# frame = tk.Frame(splash, bg="black")
# frame.grid(row=0, column=0, sticky="nsew")
# frame.grid_columnconfigure(0, weight=1)
#
# # Carregar imagens
# img_logo = ImageTk.PhotoImage(Image.open(carregar_imagem_projeto("logo_ipojucao.png")).resize((400, 120)))
# print(carregar_imagem_projeto("logo_ipojucao.png"))
# img_coracao = ImageTk.PhotoImage(Image.open(carregar_imagem_projeto("mascote_coracao.png")).resize((150, 150)))
# img_beijo = ImageTk.PhotoImage(Image.open(carregar_imagem_projeto("mascote_beijo.png")).resize((150, 150)))
#
# # Widgets
# label_logo = tk.Label(frame, image=img_logo, bg="black")
# label_logo.grid(row=0, column=0, pady=(30, 10), sticky="n")
#
# label_img = tk.Label(frame, image=img_coracao, bg="black")
# label_img.grid(row=1, column=0, pady=(10, 10), sticky="n")
#
# label_texto = tk.Label(frame, text="Carregando...", fg="white", bg="black", font=("Arial", 14))
# label_texto.grid(row=2, column=0, sticky="n")
#
# # Iniciar som e animação
# tocar_som()
# alternar_mascote()
#
# # Exibir janela
# splash.mainloop()
# #
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# import tkinter as tk
# from PIL import Image, ImageTk
# from playsound import playsound
# import threading
# import os
#
#
# from modulos.recursos.utils_imagem import carregar_imagem_projeto, fade_in_imagem
#
# def mostrar_splash_screen():
#     splash = tk.Tk()
#     splash.overrideredirect(True)
#     splash.configure(bg='black')
#
#     largura_tela = splash.winfo_screenwidth()
#     altura_tela = splash.winfo_screenheight()
#     largura_janela = 1600
#     altura_janela = 800
#     pos_x = (largura_tela - largura_janela) // 2
#     pos_y = (altura_tela - altura_janela) // 2
#     splash.geometry(f"{largura_janela}x{altura_janela}+{pos_x}+{pos_y}")
#     splash.attributes("-alpha", 0.0)
#
#     # Carregar imagens com caminho absoluto
#     try:
#         caminho1 = carregar_imagem_projeto("mascote_beijo.png")
#         caminho2 = carregar_imagem_projeto("mascote_coracao3.png")
#
#         imagem1 = Image.open(caminho1).resize((120, 120))
#         imagem2 = Image.open(caminho2).resize((120, 120))
#
#         img1 = ImageTk.PhotoImage(imagem1)
#         img2 = ImageTk.PhotoImage(imagem2)
#     except FileNotFoundError as e:
#         print("Erro ao carregar imagem:", e)
#         return
#
#     try:
#         caminho_logo = carregar_imagem_projeto("logo_ipojucao.png")
#         imagem_logo = Image.open(caminho_logo).resize((1200, 300))  # ajuste o tamanho conforme necessário
#         img_logo = ImageTk.PhotoImage(imagem_logo)
#
#         label_logo = tk.Label(splash, image=img_logo, bg='black')
#         label_logo.grid(row=2, column=0, pady=20)
#     except FileNotFoundError as e:
#         print("Erro ao carregar logo:", e)
#
#     caminho_som = carregar_imagem_projeto("clair_de_lune_prelude.mp3", subpasta="sons")
#     print("Caminho som:", caminho_som)
#     print("Existe?", os.path.exists(caminho_som))
#
#
#     label_img = tk.Label(splash, image=img1, bg='black')
#     label_img.grid(row=0, column=0)
#
#     label_texto = tk.Label(splash, text="Carregando...", fg="white", bg="black", font=("Arial", 14))
#     label_texto.grid(row=1, column=0, pady=10)
#
#     # Fade-in da janela
#     def fade_in():
#         alpha = 0.0
#         while alpha < 1.0:
#             alpha += 0.05
#             splash.attributes("-alpha", alpha)
#             splash.update()
#             splash.after(100)
#
#     # Piscar mascote
#     def piscar():
#         atual = img1
#         for _ in range(10):
#             atual = img2 if atual == img1 else img1
#             label_img.config(image=atual)
#             splash.update()
#             splash.after(300)
#
#     # Tocar som
#     def tocar_som():
#         try:
#             caminho_som = carregar_imagem_projeto("clair_de_lune_prelude.mp3", subpasta="sons")
#             playsound(caminho_som)
#         except Exception as e:
#             print("Erro ao tocar som:", e)
#
#     threading.Thread(target=tocar_som, daemon=True).start()
#     splash.after(0, fade_in)
#     splash.after(1500, piscar)
#     splash.after(72000, splash.destroy)
#     splash.mainloop()
#
# # Executar splash
# mostrar_splash_screen()
#
#
























#
# from modulos.componentes.splash_screen import mostrar_splash_screen
# from splash_screen import mostrar_splash_screen
#
#
# import tkinter as tk
# from PIL import Image, ImageTk
# from playsound import playsound
# import threading
# import os
#
#
# from modulos.recursos.utils.imagem import carregar_imagem_projeto, fade_in_imagem
# from PIL import Image
#
# # Carregar imagem
# try:
#     caminho = carregar_imagem_projeto("mascote_beijo.png")
#     imagem_pil = Image.open(caminho)
#     # redimensionar se necessário
# except FileNotFoundError as e:
#     print(e)
# #from modulos.componentes.splash_screen import mostrar_splash_screen
# #from componentes.splash_screen import mostrar_splash_screen
#
# #mostrar_splash_screen()
#
# from modulos.componentes.splash_screen import mostrar_splash_screen
#
# mostrar_splash_screen()
#
#
#
# def mostrar_splash_screen():
#     splash = tk.Tk()
#     splash.overrideredirect(True)
#     splash.geometry("300+500")
#     splash.configure(bg='black')
#     splash.attributes("-alpha", 0.0)  # Começa invisível
#
#     largura_tela = splash.winfo_screenwidth()
#     altura_tela = splash.winfo_screenheight()
#     largura_janela = 1600
#     altura_janela = 800
#     pos_x = (largura_tela - largura_janela) // 2
#     pos_y = (altura_tela - altura_janela) // 2
#     splash.geometry(f"{largura_janela}x{altura_janela}+{pos_x}+{pos_y}")
#
#     # Carregar imagens do mascote
#     #img1 = ImageTk.PhotoImage(Image.open("mascote_beijo.png").resize((120, 120)))
#     caminho = carregar_imagem_projeto("mascote_beijo.png")
#     imagem_pil = Image.open(caminho)
#
#     img2 = ImageTk.PhotoImage(Image.open("mascote_coracao3.png").resize((120, 120)))
#
#     caminho_mascote = os.path.join("imagensipojucao", "mascote_beijo.png")
#     print("Caminho mascote:", caminho_mascote)
#     print("Existe?", os.path.exists(caminho_mascote))
#
#     label_img = tk.Label(splash, image=img1, bg='black')
#     label_img.grid(row=0, column=0)
#
#     label_texto = tk.Label(splash, text="Carregando...", fg="white", bg="black", font=("Arial", 14))
#     label_texto.grid(row=1, column=0, pady=10)
#
#     # Função para fade-in
#     def fade_in():
#         alpha = 0.0
#         while alpha < 1.0:
#             alpha += 0.05
#             splash.attributes("-alpha", alpha)
#             splash.update()
#             splash.after(1500)
#
#     # Função para piscar o mascote
#     def piscar():
#         atual = img1
#         for _ in range(10):
#             atual = img2 if atual == img1 else img1
#             label_img.config(image=atual)
#             splash.update()
#             splash.after(1500)
#
#     # Tocar som em thread separada
#     def tocar_som():
#         playsound("clair_de_lune_prelude.mp3")
#
#     threading.Thread(target=tocar_som, daemon=True).start()
#     splash.after(0, fade_in)
#     splash.after(1500, piscar)
#
#     # Fechar após 4 segundos
#     splash.after(7200, splash.destroy)
#     splash.mainloop()
#
#
