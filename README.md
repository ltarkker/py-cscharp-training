# 🐍 Python & C# Training

> Exercícios e scripts de treino em Python e C# — fundamentos de programação, processamento de PDFs, TensorFlow e Azure Document Intelligence.

---

## 📁 Estrutura do Repositório

```
py-cscharp-training/
│
├── materialcs/                            # Exercícios em C#
│   ├── (test)config.cs                    # Ficheiro de configuração (teste)
│   └── (test)meu_script.cs               # Hello World em C# via CS-Script
│
├── materialpy/                            # Exercícios e scripts em Python
│   ├── variaves.py                        # Variáveis e tipos de dados básicos
│   ├── dictionary_01.py                   # Dicionários — verificação de chaves
│   ├── dictionary_02.py                   # Ciclo while com else
│   ├── else_01.py                         # Ciclo while com else (variante)
│   ├── A.py                              # Dicionários — método keys() e mutabilidade
│   ├── comp.py                            # Teste de iteráveis e funções built-in
│   ├── RoadMap.py                         # Tuplos — conversão para lista e modificação
│   ├── francesinha.py                     # Exercício competitivo — mínimo de ingredientes
│   ├── Taxis For Everybody.py             # Exercício competitivo — alocação ótima de táxis
│   ├── pdf_processor py.py                # Extração de dados de PDFs com pdfplumber e regex (JSON output)
│   └── teste.py                           # Teste de Azure Document Intelligence (layout analysis)
│
├── material-test/                         # Scripts de teste avançados
│   ├── (test)extraction.py.py             # Extração de dados de PDF com pdfplumber (estrutura base)
│   ├── (test)legend.py.py                 # Pipeline completa: extração PDF → validação → JSON output
│   ├── (test)pdfreader.py                 # OCR de PDF com pdf2image + pytesseract
│   ├── (test)tensorflow.py                # Testes unitários TensorFlow (pytest): arquitectura, dados, treino
│   ├── (test)tensorflow2.py               # Deteção de GPU com TensorFlow
│   ├── (test)tensorflow3.py               # Verificação de versão e operação básica TensorFlow
│   ├── (test)tensorflow4.py               # Cálculo de gradientes com GradientTape
│   ├── (test)tensorflow5.py               # Treino de modelo MNIST (Sequential, Dense, Dropout)
│   └── (test)teste..csproj                # Ficheiro de projeto C# (teste)
│
└── README.md
```

---

## ⚙️ Tecnologias

- **Python** — fundamentos, dicionários, tuplos, ciclos, funções
- **C#** — console apps, CS-Script
- **pdfplumber** — extração de texto e tabelas de PDFs
- **pdf2image + pytesseract** — OCR de PDFs digitalizados
- **TensorFlow / Keras** — testes de modelo, GPU, gradientes, treino MNIST
- **Azure AI Document Intelligence** — análise de layout de documentos
- **regex** — extração de dados estruturados de texto

---

## 🧠 Conceitos Abordados

- Tipos de dados em Python: `str`, `int`, `float`, dicionários, tuplos, listas
- Estruturas de controlo: `while`, `for`, `if/else`
- Programação competitiva: otimização com `Counter`, `math.ceil`
- Processamento de PDFs: extração de texto, tabelas e campos com regex, validação de totais
- OCR: conversão PDF → imagem → texto com Tesseract
- Machine Learning: modelo Sequential, Dense, Dropout, treino MNIST, GradientTape
- Azure Document Intelligence: análise de layout, extração de tabelas e linhas
- C# básico: `Console.WriteLine`, namespaces, classes

---

## 📬 Contacto

**Gonçalo Lopes Fernandes**
📧 goncalo.fernandes.2022148@my.istec.pt
