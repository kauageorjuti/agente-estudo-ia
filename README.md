# 🎓 Agente Inteligente de Estudo Dirigido

> Projeto desenvolvido por **Kaua** — Engenharia da Computação  
> Stack: `Python` + `Google Gemini API` + `Prompt Engineering`

---

## 📌 O Problema

Estudar para matérias densas de Engenharia da Computação exige muito tempo na criação de resumos manuais. Além disso, a ementa técnica muitas vezes foca na teoria, tornando difícil para o estudante criar exercícios simulados para testar o conhecimento ou enxergar como aquele conceito abstrato se aplica no mercado real.

## 💡 A Solução

Um **agente de IA** desenvolvido em Python que recebe o conteúdo bruto de uma aula e automaticamente gera três saídas estruturadas de alta qualidade:

| Saída | Descrição |
|-------|-----------|
| 📚 **Resumo Direto** | Pontos críticos em tópicos — ideal para revisão rápida antes de provas |
| 📝 **Simulado** | 5 questões de múltipla escolha nível universitário + gabarito comentado |
| 🏭 **Aplicações Reais** | 2 casos de uso detalhados do conceito na indústria de tecnologia |

---

## 📂 Formatos de Entrada Suportados

| Formato | Extensão | Caso de Uso |
|---------|----------|-------------|
| Texto | `.txt` | Anotações digitadas de aula |
| PDF | `.pdf` | Slides e apostilas do professor |
| Foto | `.jpg` `.jpeg` | Foto do quadro negro tirada em aula |
| Print | `.png` | Print de slide projetado em aula |
| Imagem Web | `.webp` | Screenshots de materiais online |

> O Gemini é **multimodal**: lê texto, PDFs e analisa imagens com visão computacional.

---

## 🏗️ Como Funciona (Arquitetura)

```
[Arquivo: .txt / .pdf / .jpg / .png / .webp]
                  ↓
     [Python detecta o tipo e carrega]
                  ↓  Prompt Engineering estruturado
        [API Google Gemini 2.5 Flash]
                  ↓
  ┌───────────────────────────────────┐
  │  📚 Resumo em tópicos             │
  │  📝 Simulado + Gabarito comentado │
  │  🏭 Aplicações reais na indústria │
  └───────────────────────────────────┘
                  ↓
     [Salvo automaticamente em .txt]
```

O segredo está no **Prompt Engineering**: o agente recebe um `system_instruction` detalhado que define seu papel, o formato exato da resposta e as regras de qualidade — garantindo saídas sempre estruturadas e úteis.

---

## ⚙️ Instalação

### Pré-requisitos
- Python 3.8+
- Conta Google (para gerar a API Key gratuita)

### 1. Clone o repositório
```bash
git clone https://github.com/SEU_USUARIO/agente-estudo-ia.git
cd agente-estudo-ia
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Configure sua API Key

Copie o arquivo de exemplo:
```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

Abra o `.env` e substitua pela sua chave:
```env
GEMINI_API_KEY=sua-chave-aqui
```

> 🔑 Obtenha sua API Key **gratuita** em: [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)  
> ✅ A chave é carregada **automaticamente** toda vez que o script roda — sem precisar configurar no terminal!

---

## ▶️ Como Usar

```bash
python agente_estudo.py
```

O terminal vai solicitar:
1. **Caminho do arquivo** — ex: `aula_redes.txt`, `slide_so.pdf` ou `foto_quadro.jpg`
2. **Nome da matéria** — ex: `Redes_de_Computadores`

O material gerado é salvo automaticamente com timestamp:
```
material_estudo_Redes_de_Computadores_20260605_143022.txt
```

### Exemplos de uso

```bash
# Com anotações de texto
python agente_estudo.py
→ Arquivo: exemplo_aula.txt
→ Matéria: Sistemas_Operacionais

# Com foto do quadro tirada em aula
python agente_estudo.py
→ Arquivo: foto_quadro_calculo.jpg
→ Matéria: Calculo_Numerico

# Com slide do professor em PDF
python agente_estudo.py
→ Arquivo: slides_redes.pdf
→ Matéria: Redes_de_Computadores
```

---

## 📁 Estrutura do Projeto

```
agente-estudo-ia/
│
├── agente_estudo.py     ← Script principal do agente
├── exemplo_aula.txt     ← Exemplo: Sistemas Operacionais
├── exemplo_redes.txt    ← Exemplo: Redes de Computadores
├── requirements.txt     ← Dependências Python
├── .env.example         ← Template de configuração (sobe pro GitHub)
├── .env                 ← Sua chave real (protegido pelo .gitignore)
├── .gitignore           ← Arquivos ignorados pelo Git
└── README.md            ← Documentação
```

---

## 🔧 Tecnologias Utilizadas

- **Python 3** — Linguagem principal
- **Google Gemini 2.5 Flash** — Modelo LLM multimodal (texto + visão)
- **google-genai** — SDK oficial do Google para a API Gemini
- **PyPDF2** — Extração de texto de arquivos PDF
- **python-dotenv** — Carregamento automático de variáveis de ambiente
- **Prompt Engineering** — Estruturação do comportamento do agente via `system_instruction`

---

## 💼 Por que esse projeto importa?

Este projeto demonstra que é possível ir além do uso básico de IA como "oráculo para perguntas soltas". Aqui, a IA foi integrada em um **fluxo automatizado (agente)** que:

- Aceita **múltiplos formatos** de entrada (texto, PDF e imagens)
- Processa com **instruções estruturadas** (Prompt Engineering)
- Entrega **múltiplas saídas úteis** e formatadas como output

**Habilidades demonstradas:** `Python` · `API Integration` · `Prompt Engineering` · `Multimodal AI` · `Automação de Processos`

---

## 📄 Licença

MIT License — sinta-se livre para usar e modificar.
