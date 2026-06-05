# -*- coding: utf-8 -*-
"""
===============================================================
  AGENTE INTELIGENTE DE ESTUDO DIRIGIDO
  Desenvolvido por: Kaua
  API: Google Gemini (Multimodal)
  Descricao: Transforma conteudo bruto de aulas em:
    1. Resumo conciso dos pontos criticos
    2. Simulado com 5 questoes de multipla escolha + gabarito
    3. Aplicacoes reais do conceito na industria de tecnologia

  Formatos suportados:
    - .txt  (anotacoes de aula)
    - .pdf  (slides e apostilas)
    - .jpg / .jpeg / .png / .webp (fotos do quadro, prints de slides)
===============================================================
"""

import sys
import os
import datetime

# Fix encoding para terminal Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Carrega automaticamente as variaveis do arquivo .env
load_dotenv()

# --- Configuracao da API ---------------------------------------------------
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "SUA_CHAVE_AQUI")

# Extensoes de imagem suportadas e seus MIME types
MIME_TYPES_IMAGEM = {
    ".jpg":  "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png":  "image/png",
    ".webp": "image/webp",
}

# --- Prompt do Agente ------------------------------------------------------
SYSTEM_PROMPT = """Voce e um Agente de Estudo Ativo de nivel universitario, especializado em Engenharia da Computacao.
Seu objetivo e transformar conteudo academico bruto em material de estudo de alta eficacia.

Ao receber um texto, PDF ou imagem com conteudo de aula, voce SEMPRE deve gerar exatamente tres secoes:

---

## SECAO 1 - RESUMO DIRETO

Crie um resumo conciso em topicos (bullet points), focado nos conceitos mais importantes e nas definicoes que costumam cair em prova.
- Use linguagem clara e direta
- Destaque termos tecnicos em **negrito**
- Organize por subtopicos se necessario
- Maximo de 15 topicos

---

## SECAO 2 - SIMULADO (5 Questoes de Multipla Escolha)

Crie 5 questoes de multipla escolha de nivel academico sobre o conteudo fornecido.

Formato obrigatorio para cada questao:
**Questao X:** [enunciado da questao]
a) [alternativa]
b) [alternativa]
c) [alternativa]
d) [alternativa]
e) [alternativa]

Apos as 5 questoes, adicione:
### GABARITO COMENTADO
**Q1:** Letra [X] - [explicacao objetiva do porque e a correta]
**Q2:** Letra [X] - [explicacao]
(para todas as questoes)

---

## SECAO 3 - APLICACOES REAIS NA INDUSTRIA

Descreva 2 aplicacoes praticas e detalhadas de como este conceito e utilizado no mercado de tecnologia real.
Para cada aplicacao, mencione:
- O contexto de uso (qual empresa/setor)
- Como o conceito resolve o problema
- O impacto concreto gerado

---

Seja preciso, tecnico e didatico. Nunca omita nenhuma das tres secoes."""


# --- Funcoes de leitura de arquivos ----------------------------------------

def ler_conteudo_txt(caminho_arquivo: str) -> str:
    """Le arquivo de texto simples."""
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        conteudo = f.read()
    print(f"[OK] Arquivo TXT lido! ({len(conteudo)} caracteres)")
    return conteudo


def ler_conteudo_pdf(caminho_arquivo: str) -> str:
    """Le arquivo PDF e extrai o texto de todas as paginas."""
    try:
        import PyPDF2
    except ImportError:
        print("[ERRO] PyPDF2 nao encontrado. Execute: pip install PyPDF2")
        sys.exit(1)

    texto_total = []
    with open(caminho_arquivo, "rb") as f:
        leitor = PyPDF2.PdfReader(f)
        total_paginas = len(leitor.pages)
        print(f"[PDF] {total_paginas} pagina(s) detectada(s).")
        for i, pagina in enumerate(leitor.pages):
            texto = pagina.extract_text()
            if texto:
                texto_total.append(texto)
            print(f"   Lendo pagina {i+1}/{total_paginas}...", end="\r")

    conteudo = "\n".join(texto_total)
    print(f"\n[OK] PDF lido! ({len(conteudo)} caracteres extraidos)")
    return conteudo


def ler_conteudo_imagem(caminho_arquivo: str) -> tuple:
    """
    Le uma imagem e retorna os bytes + mime type.
    O Gemini processa a imagem diretamente (visao computacional).
    Suporta: .jpg, .jpeg, .png, .webp
    """
    extensao = os.path.splitext(caminho_arquivo)[1].lower()
    mime_type = MIME_TYPES_IMAGEM[extensao]

    with open(caminho_arquivo, "rb") as f:
        dados_imagem = f.read()

    tamanho_kb = len(dados_imagem) / 1024
    print(f"[OK] Imagem lida! ({tamanho_kb:.1f} KB | {mime_type})")
    print("     O Gemini vai analisar o conteudo visual da imagem...")
    return dados_imagem, mime_type


def carregar_conteudo(caminho: str):
    """
    Detecta o tipo de arquivo e carrega o conteudo.
    Retorna: (tipo, dados)
      - tipo "texto": dados = string com o texto
      - tipo "imagem": dados = (bytes, mime_type)
    """
    if not os.path.exists(caminho):
        print(f"[ERRO] Arquivo nao encontrado: '{caminho}'")
        sys.exit(1)

    extensao = os.path.splitext(caminho)[1].lower()

    if extensao == ".txt":
        return "texto", ler_conteudo_txt(caminho)
    elif extensao == ".pdf":
        return "texto", ler_conteudo_pdf(caminho)
    elif extensao in MIME_TYPES_IMAGEM:
        return "imagem", ler_conteudo_imagem(caminho)
    else:
        formatos = ".txt, .pdf, .jpg, .jpeg, .png, .webp"
        print(f"[ERRO] Formato '{extensao}' nao suportado.")
        print(f"       Use um dos formatos: {formatos}")
        sys.exit(1)


# --- Funcao principal do agente -------------------------------------------

def acionar_agente_gemini(tipo: str, dados) -> str:
    """
    Envia o conteudo para o Gemini e retorna o material de estudo.
    Suporta tanto texto (str) quanto imagem (bytes + mime_type).
    """
    print("\n[AGENTE] Acionando o Agente de Estudo via API do Gemini...")
    print("         Aguarde, processando o conteudo...\n")

    client = genai.Client(api_key=GEMINI_API_KEY)

    # Monta o conteudo conforme o tipo de entrada
    if tipo == "texto":
        # Entrada de texto: envia como string
        conteudo_envio = [
            f"""Processe o seguinte conteudo academico e gere o material de estudo completo nas tres secoes:

---INICIO DO CONTEUDO---
{dados}
---FIM DO CONTEUDO---"""
        ]

    elif tipo == "imagem":
        # Entrada de imagem: envia os bytes + instrucao de texto
        dados_imagem, mime_type = dados
        conteudo_envio = [
            types.Part.from_bytes(data=dados_imagem, mime_type=mime_type),
            "Analise esta imagem de conteudo academico e gere o material de estudo completo nas tres secoes solicitadas.",
        ]

    resposta = client.models.generate_content(
        model="models/gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            max_output_tokens=4096,
            temperature=0.7,
        ),
        contents=conteudo_envio,
    )

    return resposta.text


def salvar_resultado(material_gerado: str, nome_materia: str) -> str:
    """Salva o material gerado em arquivo .txt com timestamp."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    nome_arquivo = f"material_estudo_{nome_materia}_{timestamp}.txt"

    with open(nome_arquivo, "w", encoding="utf-8") as f:
        f.write("=" * 65 + "\n")
        f.write("  MATERIAL DE ESTUDO GERADO PELO AGENTE IA\n")
        f.write(f"  Materia: {nome_materia}\n")
        f.write(f"  Gerado em: {datetime.datetime.now().strftime('%d/%m/%Y as %H:%M:%S')}\n")
        f.write("=" * 65 + "\n\n")
        f.write(material_gerado)

    print(f"\n[SALVO] Material salvo em: '{nome_arquivo}'")
    return nome_arquivo


# --- Execucao principal ---------------------------------------------------

def main():
    print("=" * 65)
    print("  AGENTE INTELIGENTE DE ESTUDO DIRIGIDO")
    print("  Powered by Google Gemini (Multimodal) | by Kaua")
    print("=" * 65)

    if GEMINI_API_KEY == "SUA_CHAVE_AQUI":
        print("\n[AVISO] Configure sua API Key do Gemini!")
        print("  1. Acesse: https://aistudio.google.com/app/apikey")
        print("  2. Crie uma API Key gratuita")
        print("  3. No terminal: set GEMINI_API_KEY=sua-chave")
        sys.exit(1)

    print("\n[ENTRADA] Informe o arquivo com o conteudo da aula.")
    print("  Formatos suportados:")
    print("    Texto  -> .txt  (anotacoes de aula)")
    print("    PDF    -> .pdf  (slides, apostilas)")
    print("    Imagem -> .jpg .png .webp (foto do quadro, print de slide)\n")

    caminho_arquivo = input("  Caminho do arquivo: ").strip().strip('"')
    nome_materia = input("  Nome da materia (ex: Sistemas_Operacionais): ").strip().replace(" ", "_")
    if not nome_materia:
        nome_materia = "materia"

    print()
    tipo, dados = carregar_conteudo(caminho_arquivo)

    # Para texto, verifica se nao esta vazio
    if tipo == "texto" and len(dados.strip()) < 50:
        print("[ERRO] Conteudo muito curto. Verifique o arquivo.")
        sys.exit(1)

    material_gerado = acionar_agente_gemini(tipo, dados)

    print("-" * 65)
    print("MATERIAL DE ESTUDO GERADO:")
    print("-" * 65)
    print(material_gerado)
    print("-" * 65)

    arquivo_saida = salvar_resultado(material_gerado, nome_materia)

    print("\n[CONCLUIDO] Agente finalizado com sucesso!")
    print(f"  Seu material esta pronto: {arquivo_saida}")
    print("=" * 65)


if __name__ == "__main__":
    main()
