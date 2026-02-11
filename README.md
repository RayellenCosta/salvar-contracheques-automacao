# 💼 Automação de Organização de Contracheques

## 📌 Descrição do Projeto

Este projeto tem como objetivo automatizar o processo de organização de contracheques em PDF, realizando a separação e armazenamento automático em pastas estruturadas por ano e mês.

A solução integra **Excel (VBA)** com **Python**, permitindo que o usuário execute a automação de forma simples através de uma macro.

---

## 🎯 Objetivo

Reduzir o tempo gasto na organização manual de contracheques e eliminar erros humanos no arquivamento de documentos.

O projeto foi desenvolvido com foco em:

- Automação de tarefas repetitivas
- Padronização de estrutura de arquivos
- Ganho de produtividade
- Integração entre tecnologias (VBA + Python)

---

## 🛠 Tecnologias Utilizadas

- **Python**
- **Excel VBA (Macro)**
- **Batch Script (.bat)**
- Manipulação de arquivos e diretórios (os, shutil)
- Estruturação de pastas automatizada

---

## ⚙️ Como Funciona

1. O usuário executa a macro no Excel.
2. A macro chama um script `.bat`.
3. O `.bat` executa o script Python.
4. O Python:
   - Lê os arquivos de contracheque
   - Cria automaticamente a estrutura de pastas:
     ```
     CONTRACHEQUES/
        ├── 2024/
        │    ├── 01/
        │    ├── 02/
        │    └── ...
        └── 2025/
     ```
   - Move e organiza os PDFs corretamente

---

## 🚀 Como Executar

1. Certifique-se de ter o **Python instalado**.
2. Abra o arquivo `Macro Contracheques.xlsm`.
3. Habilite as macros.
4. Execute a macro de automação.
5. Os arquivos serão organizados automaticamente nas pastas corretas.

---

## 📂 Estrutura do Projeto

```
salvar-contracheques-automacao/
│
├── Macro Contracheques.xlsm
├── SalvarCONTRACHEQUE.py
├── RodarPython.bat
├── .gitignore
│
├── CONTRACHEQUES/   (arquivos organizados por ano/mês)
└── SALVOS/          (PDFs gerados automaticamente)
```

---

## 🧠 Aprendizados

Durante o desenvolvimento deste projeto, foram aplicados conceitos como:

- Automação de processos administrativos
- Integração entre sistemas
- Manipulação de arquivos com Python
- Versionamento com Git
- Organização profissional de repositório

---

## 📸 Demonstração

![Demonstração](https://github.com/user-attachments/assets/f02d45c8-c3cb-4641-acb8-0254d73b2783)

---

## 👩‍💻 Autora

Desenvolvido por **Rayellen Costa**  
Em transição para a área de Tecnologia com foco em Automação e Análise de Dados.
