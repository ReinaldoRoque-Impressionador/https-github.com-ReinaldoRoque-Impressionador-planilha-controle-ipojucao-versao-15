# aba_itau.py

import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
import requests
import pprint

# Sons e utilitários
# Banco e mensagens

# Validação e dados compartilhados
from modulos.banco.database import SessionLocal
database = SessionLocal()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# itau_api_key = "https://oauthd.itau/identity/connect/token"
# itau_link_api = "https://secure.api.itau/pix_recebimentos_conciliacoes/v2"


# 🔐 Simulação de geração de token
def gerar_token_pagamento(cliente_id):
    print(f"🔐 Gerando token de pagamento para cliente {cliente_id}")
    return "token_simulado_123"

# 🔑 Credenciais simuladas
itau_api_key = "https://oauthd.itau/identity/connect/token"
itau_link_api = "https://secure.api.itau/pix_recebimentos_conciliacoes/v2"
itau_client_id = "ed184230-cae3-3517-839e-a15e07ca9327"
itau_client_secret = "f151063b-693e-43e0-b0d6-6ffa5c124225"
itau_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."

# 📦 Parâmetros simulados para requisição
parametros = {
    "Authorization": f"Bearer {itau_token}",
    "x-itau-apikey": itau_api_key,
    "x-itau-correlationID": "123e4567-e89b-12d3-a456-426614174000",
    "ispb_decodificador": "60701190",
    "numero_documento_decodificador": "41034181840",
    "url": "https://spi-h.itau.com.br/pix/qr/v1/c3d189b4-c859-4218-b9de-b44594755a2e",
    "qrcode_emv": "000201010211...",
    "pix_link": "https://pix.bcb.gov.br/qr/...",
    "codigo_municipio": "2304458",
    "data_prevista_pagamento": "2023-08-28T12:00:00.0Z",
    "agencia": "1234",
    "conta": "56789-0",
    "txid": "abc123def456ghi789jkl012mno345",
    "chave": "chave_pix@exemplo.com",
    "solicitacaoPagador": "Favor informar o número do pedido",
    "infoAdicionais": [
        {"nome": "Campo 1", "valor": "Informação Adicional 1"}
    ]
}

# 🔄 Simulação de requisição à API
def consultar_pix():
    try:
        resposta = requests.get(itau_link_api, params=parametros)
        if resposta.status_code == 200:
            dados_requisicao = resposta.json()
            pprint.pprint(dados_requisicao)
            messagebox.showinfo("Consulta Pix", "Consulta realizada com sucesso!")
        else:
            messagebox.showwarning("Erro", f"Erro na requisição: {resposta.status_code}")
    except Exception as e:
        messagebox.showerror("Falha", f"Falha ao consultar API do Itaú:\n{e}")

# 🖼️ Rodapé com imagem
def rodape_imagem(frame_pai):
    caminho_img = os.path.join("imagensipojucao", "rodape", "footer.png")
    if os.path.exists(caminho_img):
        img = Image.open(caminho_img).resize((1000, 80))
        img_tk = ImageTk.PhotoImage(img)
        rodape = tk.Label(frame_pai, image=img_tk)
        rodape.image = img_tk
        rodape.grid(row=999, column=0, columnspan=999, sticky="ew")
    else:
        print("Imagem do rodapé não encontrada.")

# 🖱️ Interface principal da aba Itaú
def criar_aba_itau(notebook):
    aba = ttk.Frame(notebook)
    notebook.add(aba, text="Itaú")

    # Título
    titulo = ttk.Label(aba, text="Consulta Pix - Itaú", font=("Arial", 16))
    titulo.grid(row=0, column=0, padx=20, pady=20)

    # Botão de consulta
    botao_consulta = ttk.Button(aba, text="Consultar Pix", command=consultar_pix)
    botao_consulta.grid(row=1, column=0, padx=20, pady=10)

    # Rodapé
    rodape_imagem(aba)

    return aba











































# from tkinter import ttk
# from recursos.utilitarios import caminho_arquivo
#
# from abas import dados_compartilhados as dc
#
# from abas.aba_som import som_login, som_relatorio, tocar_trilha, alternar_som_estado
# import requests
# import pprint

# importações após reestruturação do projeto

# e qualquer biblioteca de API externa (requests, etc.)

#específicamente para a aba_itau
# from modulos.banco.database import SessionLocal
# database = SessionLocal()
#expecificamente para a aba_itau


# importações após reestruturação do projeto

# modulos/recursos/aba_itau.py
#
# def gerar_token_pagamento(cliente_id):
#     # Aqui você colocaria a lógica de requisição à API do Itaú
#     print(f"🔐 Gerando token de pagamento para cliente {cliente_id}")
#     return "token_simulado_123"
#
#
# itau_api_key = "https://oauthd.itau/identity/connect/token"
#
# itau_link_api = "https://secure.api.itau/pix_recebimentos_conciliacoes/v2"
#

#client id
#ed184230-cae3-3517-839e-a15e07ca9327
#uuid = "ed184230-cae3-3517-839e-a15e07ca9327"


#client secret: f151063b-693e-43e0-b0d6-6ffa5c124225



#token: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJlZDE4NDIzMC1jYWUzLTM1MTctODM5ZS1hMTVlMDdjYTkzMjciLCJleHAiOjE3NTE2ODI0MTEsImlhdCI6MTc1MTY4MjExMSwic291cmNlIjoic3RzLXNhbmRib3giLCJlbnYiOiJQIiwiZmxvdyI6IkNDIiwic2NvcGUiOiJjYXNobWFuYWdlbWVudC1jb25zdWx0YWJvbGV0b3MtdjEtYXdzLXNjb3BlIiwidXNlcm5hbWUiOiJyb3F1ZXJlaW5hbGRvQGdtYWlsLmNvbSIsIm9yZ2FuaXphdGlvbk5hbWUiOiJBdXRvIENhZGFzdHJvIn0.Xsk2qW7L7IVjxajW-0lhrw7tENRnFSjMQBTWAUP0nCo


#Cobrança imediata (indireto)

#post   //{id_cobranca_imediata_pix}

#patch   /cobrancas_imediata_pix

#get   / cobrancas_imediata_pix/{id_cobanca_imediata_pix}/qrcode



#COBRANÇA COM VENCIMENTO (indireto)

#post /cobrancas_vencimento_pix

#patch  /cobrancas_vencimento_pix/{id_cobranca_vencimento_pix}

#get  /cobrancas_vencimento_pix/{id_cobranca_vencimento_pix}/qrcode









# parametros = {
#     Authorizations: # "TOKEN ATUALIZADO"  "oauth2"  "Bearer seu_token_aqui",  # Use o token correto
#     x-itau-apikey: "https://oauthd.itau/identity/connect/token"  # "sua_api_key"
#     x-itau-correlationID: "^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$", # "sua_correlation_id"
#
#     ispb_decodificador: "60701190"   # "string (ISPB)",
#     numero_documento_decodificador: "41034181840"  # "string (Número do Documento)",
#     url: "spi-h.itau.com.br/pix/qr/v1/c3d189b4-c859-4218-b9de-b44594755a2e",
#     #string (URL)",
#     qrcode_emv: "00020101021126860014BR.GOV.BCB.PIX2564spi-h.itau.com.br/pix/qr/v1/323d1438-0ed3-4525-ae9f-7e856c7f15c25204000053039865802BR5907Eduardo6009SAO PAULO62070503***6304966E"
#     pix_link: "https://pix.bcb.gov.br/qr/MDAwMjAxMDEwMjExMjY5NTAwMTRCUi5HT1YuQkNCLlBJWDI1NzNzcGkuaG9tLmNsb3VkLml0YXUuY29tLmJyL2RvY3VtZW50b3MvZjJiYzU5NmMtNWFkNi00YjhiLTlhMDEtNmQxMWNmY2YzZDAxNTIwNDAwMDA1MzAzOTg2NTQwOTk5OTkwMC4wMDU4MDJCUjU5MTBOZXltYXIgQ1BGNjAwOVNBTyBQQVVMTzYyNjAwNTIyOHJ4WmJGcldTNHVhQVcwUno4ODlBUTUwMzAwMDE3QlIuR09WLkJDQi5CUkNPREUwMTA1MS4wLjA2MzA0Q0YxMg==" # "string (PIX Link)",
#     codigo_municipio: "2304458"  #"string (Código Município)",
#     data_prevista_pagamento: "2023-08-28T12:00:00.0Z"   #"string (Data)",
#     agencia: "string (Agência)",
#     conta: "string (Conta)",
#}


# parametros = {
#     "Authorizations": "Bearer seu_token_aqui",
#     "x-itau-apikey": "sua_api_key",
#     "x-itau-correlationID": "123e4567-e89b-12d3-a456-426614174000",
#     "ispb_decodificador": "60701190",
#     "numero_documento_decodificador": "41034181840",
#     "url": "https://spi-h.itau.com.br/pix/qr/v1/c3d189b4-c859-4218-b9de-b44594755a2e",
#     "qrcode_emv": "000201010211...",
#     "pix_link": "https://pix.bcb.gov.br/qr/...",
#     "codigo_municipio": "2304458",
#     "data_prevista_pagamento": "2023-08-28T12:00:00.0Z",
#     "agencia": "1234",
#     "conta": "56789-0",
#     "txid": "abc123def456ghi789jkl012mno345",
#     "chave": "chave_pix@exemplo.com",
#     "solicitacaoPagador": "Favor informar o número do pedido",
#     "infoAdicionais": [
#         {"nome": "Campo 1", "valor": "Informação Adicional 1"}
#     ]
# }


# itau_api_key = "https://oauthd.itau/identity/connect/token"
#
# itau_link_api = "https://secure.api.itau/pix_recebimentos_conciliacoes/v2"
#