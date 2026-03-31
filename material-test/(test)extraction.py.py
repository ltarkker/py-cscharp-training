import pdfplumber
import re

def extract_pdf_data(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        #Inicializar estrutura de dados
        extracted_data = {
            "header": {},
            "line_items": [],
            "cartoon_totals": {},
            "total_delivery": ""
        }

        #Processar cada página
        for page in pdf.pages:
            text = page.extract_text()
            tables = page.extract_tables()
    
            #Extrair Cabeçalho (apenas na primeira página)
            if page.page_number == 1:
                extracted_data["header"] = extract_header (text)

            #Extrair itens das tabelas
            extracted_data["line_items"].extend(extracted_line_items(tables))

            #Extrair totais do cartoon
            extracted_data["cartoon_totals"].update(extract_cartoon_totals(text))

            #Extrair total delivery
            if not extracted_data["total_delivery"]:
                extracted_data["tptal_delivery"] = extract_total_delivery(text)

        return extracted_data
    
