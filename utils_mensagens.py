#from datetime import datetime, timedelta
import datetime
def enviar_mensagem_whatsapp(numero, mensagem):
    agora = datetime.datetime.now()
    hora = agora.hour
    minuto = agora.minute + 2  # agenda para 2 minutos depois

    try:
        kit.sendwhatmsg(numero, mensagem, hora, minuto)
        print(f"✅ Mensagem agendada para {numero} às {hora}:{minuto}")
    except Exception as e:
        print(f"❌ Erro ao enviar mensagem: {e}")


def gerar_msg_servico(cliente, texto_relatorio):
    return f"Olá, {cliente['nome']}! 🐾 Aqui está o resumo dos serviços prestados:\n{texto_relatorio}"

def gerar_msg_pix(pix_link):
    return f"Para pagamento via PIX, utilize o seguinte link ou QRCode:\n{pix_link}"

def gerar_msg_explicativa(validade=None):
    if not validade:
        validade = (datetime.now() + timedelta(days=3)).strftime('%d/%m/%Y')
    return (
        f"O pagamento é válido até {validade}. 💰\n"
        "Para confirmar o serviço, recomendamos realizar o pagamento até esta data.\n"
        "Qualquer dúvida, estamos à disposição!"
    )

def gerar_msg_admin(nome, relatorio_texto):
    return f"📋 Relatório do sistema para {nome}:\n{relatorio_texto}"




def formatar_mensagem_bancaria():
    nome_cliente = dc.entry_nome_cliente.get().strip()
    nome_pet = dc.entry_nome_pet.get().strip()
    data_servico = dc.calendario_servico.get_date().strftime("%d/%m/%Y")
    status_pagamento = dc.var_status_pagamento.get()
    forma_pagamento = dc.var_pagamento.get()
    tipo_pacote = dc.variaveis.get("var_tipo_pacote", tk.StringVar()).get()

    servicos, valores = coletar_servicos_selecionados()
    total = 0.0
    linhas_servicos = []

    for servico in servicos:
        valor = valores.get(servico, 0.0)
        linhas_servicos.append(f"• {servico}: R$ {valor:.2f}")
        total += valor

    # Aplicar descontos gerais
    desconto_fixo = dc.entry_desconto_fixo.get().strip()
    desconto_percentual = dc.entry_desconto_percentual.get().strip()

    if desconto_fixo:
        try:
            total -= float(desconto_fixo.replace(",", "."))
        except:
            pass

    if desconto_percentual:
        try:
            percentual = float(desconto_percentual.replace(",", ".")) / 100
            total *= (1 - percentual)
        except:
            pass

    total = max(total, 0.0)

    # Montagem da mensagem
    mensagem = f"""Olá {nome_cliente}! 🐾

Aqui está o resumo dos serviços prestados para o pet *{nome_pet}* no dia {data_servico}:

{chr(10).join(linhas_servicos)}

Forma de pagamento: *{forma_pagamento if status_pagamento == "pago" else "A definir"}*
Status: *{status_pagamento}*
{f"Tipo de pacote: *{tipo_pacote}*" if tipo_pacote else ""}

💰 *Total com desconto: R$ {total:.2f}*

Agradecemos pela preferência! 💙"""

    return mensagem





















# def formatar_mensagem_bancaria(
#     cliente,
#     pet_nome,
#     valor,
#     desconto=None,
#     vencimento=None,
#     chave_pix=None,
#     pix_link=None,
#     servicos=None,
#     tipo_pacote=None,
#     data_inicial=None,
#     data_final=None
# ):
#     """
#     Gera uma mensagem bancária personalizada com detalhes dos serviços ou pacotes.
#
#     :param cliente: dict com pelo menos 'nome'
#     :param pet_nome: nome do PET
#     :param valor: valor total (float ou str)
#     :param desconto: valor de desconto (float ou str)
#     :param vencimento: data de vencimento (str)
#     :param chave_pix: chave Pix
#     :param pix_link: link Pix
#     :param servicos: lista de serviços selecionados
#     :param tipo_pacote: 'Quinzenal', 'Mensal' ou None
#     :param data_inicial: início do pacote (str)
#     :param data_final: fim do pacote (str)
#     :return: mensagem formatada (str)
#     """
#     nome = cliente.get("nome", "Cliente")
#     valor_formatado = f"R$ {float(valor):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
#     desconto_formatado = ""
#     if desconto:
#         desconto_formatado = f"Desconto aplicado: R$ {float(desconto):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
#
#     if not vencimento:
#         vencimento = (datetime.now() + timedelta(days=3)).strftime('%d/%m/%Y')
#
#     mensagem = (
#         f"Olá, {nome}! 🐶🐾\n"
#         f"Serviços para o PET: {pet_nome}\n"
#         f"Vencimento: {vencimento}\n"
#     )
#
#     if tipo_pacote:
#         mensagem += f"📦 Pacote {tipo_pacote} — Período: {data_inicial} até {data_final}\n"
#
#     if servicos:
#         mensagem += "\n🛠️ Serviços contratados:\n"
#         for servico in servicos:
#             mensagem += f"• {servico}\n"
#
#     if desconto_formatado:
#         mensagem += f"\n💸 {desconto_formatado}\n"
#
#     mensagem += f"\n💰 Valor total: {valor_formatado}\n"
#
#     if chave_pix:
#         mensagem += f"🔑 Chave Pix: {chave_pix}\n"
#     if pix_link:
#         mensagem += f"🔗 Link Pix: {pix_link}\n"
#
#     mensagem += "\nEstamos à disposição para qualquer dúvida! 💬"
#     return mensagem
#
#




