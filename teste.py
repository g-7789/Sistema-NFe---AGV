from flask import Flask, render_template, request, redirect, url_for

import xml.etree.ElementTree as ET 
import glob

app = Flask(__name__)

@app.route("/ler_notas_fiscais", methods = ["GET", "POST"])
def ler_notas_fiscais():
    mensagem = ""
    if request.method == "POST":
        importar_notas = request.form["importarNotas"]

    pastaNotas = "Notas_fiscais_xml1"

    tree = ET.parse(f"{pastaNotas}/nfe_000001.xml")
    root = tree.getroot()

    ns = {"nfe": "http://www.portalfiscal.inf.br/nfe"}

    todos_arquivos_xml = glob.glob(f"{pastaNotas}**/*.xml", recursive = True)
    print (f"Todos os arquivos: {todos_arquivos_xml}")

    for caminho in todos_arquivos_xml:
        tree = ET.parse(caminho)
        root = tree.getroot()

        for element in root.findall(".//nfe:emit", ns):
            nome = element.find("nfe:xNome", ns)
            cnpj = element.find("nfe:CNPJ", ns)  
            
            print(f"Arquivo: {caminho}")
            print(f"Nome: {nome.text if nome is not None else 'N/A'}")
            print(f"CNPJ: {cnpj.text if cnpj is not None else 'N/A'}\n")

    # for element in root.findall(".//nfe:dest", ns):
    #     nome = element.find("nfe:xNome", ns)
    #     cnpj = element.find("nfe:CNPJ", ns)  
        
    #     print(f"Arquivo: {caminho}")
    #     print(f"Nome do dest: {nome.text if nome is not None else 'N/A'}")
    #     print(f"CNPJ do dest: {cnpj.text if cnpj is not None else 'N/A'}\n")


# import xmltodict
# from reportlab.lib.pagesizes import A4
# from reportlab.pdfgen import canvas

# # Caminhos
# xml_file = "Nota_fiscais_xml1/nfe_000001.xml"
# pdf_file = "danfe.pdf"

# # 1️⃣ Ler o XML
# with open(xml_file, "r", encoding="utf-8") as file:
#     xml_data = xmltodict.parse(file.read())

# nfe = xml_data["nfeProc"]["NFe"]["infNFe"]
# ns = {"nfe": "http://www.portalfiscal.inf.br/nfe"}

# # 2️⃣ Pegar informações principais
# emit = nfe["emit"]
# dest = nfe["dest"]
# ide = nfe["ide"]
# total = nfe["total"]["ICMSTot"]

# # 3️⃣ Criar o PDF
# pdf = canvas.Canvas(pdf_file, pagesize=A4)

# pdf.setTitle("DANFE Gerado por Gustavo 😎")

# pdf.drawString(50, 800, f"Nota Fiscal: {ide['nNF']}")
# pdf.drawString(50, 785, f"Série: {ide['serie']}")
# pdf.drawString(50, 765, f"Emitente: {emit['xNome']}")
# pdf.drawString(50, 750, f"Destinatário: {dest['xNome']}")
# pdf.drawString(50, 735, f"Valor Total: R$ {total['vNF']}")

# y = 700
# pdf.drawString(50, y, "Produtos:")
# y -= 15

# # 4️⃣ Listar produtos
# for det in nfe["det"]:
#     prod = det["prod"]
#     pdf.drawString(60, y, f"- {prod['xProd']}  ({prod['qCom']} un)  R$ {prod['vProd']}")
#     y -= 15

# pdf.save()
# print("✅ DANFE gerado com sucesso!")




#Lê individualmente V
    # nome_texto = nome.text if nome is not None else "N/A"
    # cnpj_texto = cnpj.text if cnpj is not None else "N/A"
    # print(f"Nome: {nome_texto}")
    # print(f"CNPJ: {cnpj_texto}")