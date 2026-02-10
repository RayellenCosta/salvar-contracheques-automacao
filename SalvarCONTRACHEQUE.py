# SalvarCONTRACHEQUE

import pandas as pd # Biblioteca para leitura de excel
import os
from pypdf import PdfReader # Biblioteca para leitura de PDF
from pypdf import PdfWriter # Biblioteca para salvar PDF

# LER PLANILHA 
caminho_excel = r"C:\Users\user\Downloads\SALVAR CONTRACHEQUES AUTOMACAO\Macro Contracheques.xlsm" # Planilha referente à macro
df = pd.read_excel(caminho_excel, header=None)

ano = str(int(df.iloc[1,1])).strip() # Célula B2
mes = str(int(df.iloc[2,1])).zfill(2).strip() #Célula B3
matricula = str(df.iloc[3,1]).strip() #Célula B4

# PASTAS PRINCIPAIS
pasta_pdfs = r"C:\Users\user\Downloads\SALVAR CONTRACHEQUES AUTOMACAO\CONTRACHEQUES"
pasta_salvos = r"C:\Users\user\Downloads\SALVAR CONTRACHEQUES AUTOMACAO\SALVOS"

# ACESSAR A PASTA ANO
pasta_ano = os.path.join(pasta_pdfs,str(ano))

if not os.path.exists(pasta_ano):
    print("Pasta não encontrada! Favor informar um ano válido.")
    exit()

# ACESSAR A PASTA MES
pasta_mes = os.path.join(pasta_ano,str(mes).zfill(2))

if not os.path.exists(pasta_mes):
    print("Pasta não encontrada! Favor informar um mês válido.")
    exit()

# LISTAR ARQUIVOS PDF
arquivos = [arq for arq in os.listdir(pasta_mes) if arq.lower().endswith(".pdf")] # Lista todos os arquivos PDF; analisa um por um (chama temporariamente cada arquivo de arq a partir da criação da lista); transforma o nome em letra minúscula; garante que todos os arquivos terminem em .pdf

# LER ARQUIVOS PDF
for pdf in arquivos:
    caminho_pdf = os.path.join(pasta_mes,pdf)
    leitor = PdfReader(caminho_pdf)

    # LER PÁGINA POR PÁGINA
    for num_pagina, pagina in enumerate(leitor.pages):
        texto_pagina = pagina.extract_text() or ""

        # SALVAR PDF CASO MATRÍCULA ESTEJA NA PÁGINA
        if matricula in texto_pagina:
            writer = PdfWriter()
            writer.add_page(pagina)

            # NOMEAR ARQUIO
            nome_arquivo = f"{matricula} - {str(mes).zfill(2)}.{ano}.pdf"

            # CAMINHO DO ARQUIVO NA PASTA SALVOS
            caminho_saida = os.path.join(pasta_salvos, nome_arquivo)

            #SALVAR
            with open(caminho_saida, "wb") as f:
                writer.write(f)

                print(f"Página encontrada no arquivo: {pdf}.")
                print(f"Página: {num_pagina + 1}.")
                print(f"Arquivo salvo em: {caminho_saida}.")

                break
            