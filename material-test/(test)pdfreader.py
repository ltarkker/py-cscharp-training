# Instalações:
# pip install pdf2image pytesseract
# Baixe o Tesseract: https://github.com/UB-Mannheim/tesseract/wiki

from pdf2image import convert_from_path
import pytesseract

# Converte PDF para imagens
paginas = convert_from_path("ocrpdf/SHIPPING NOTIFICATION_5494065.PDF", dpi=300)

texto = ""
for i, imagem in enumerate(paginas):
    texto += pytesseract.image_to_string(imagem, lang='por')  # Altere 'por' para o idioma necessário

print(texto)