"""Configuration for the Digital Safety / Cybersecurity Awareness survey.

Column matching uses normalized substrings so that minor spreadsheet-header
changes (line wrapping, accents, punctuation) do not break the analysis.
"""
from __future__ import annotations

MIN_CELL_SIZE = 5
POSITIVE_RATING_THRESHOLD = 4
PLAUSIBLE_AGE_RANGE = (10, 100)

COLUMN_ALIASES = {
    "timestamp": ["carimbo de data/hora", "timestamp"],
    "consent": ["você concorda em participar voluntariamente"],
    "age": ["idade em anos completos"],
    "occupation": ["profissão, trabalho ou ocupação", "profissao trabalho ocupacao"],
    "frequency": ["com que frequência você utiliza a internet", "frequencia voce utiliza a internet"],
    "channels": ["por onde você costuma receber mensagens com links"],
    "phishing": ["você já ouviu falar em phishing", "voce ja ouviu falar em phishing"],
    "indicators": ["o que faria você desconfiar de uma mensagem recebida pela internet"],
    "scenario_bank": ["você recebe uma mensagem dizendo que sua conta bancária será bloqueada"],
    "scenario_family": ["uma pessoa diz ser seu familiar, informa que trocou de número"],
    "scenario_store": ["você encontra uma loja desconhecida oferecendo um celular"],
    "scenario_code": ["alguém pede o código de verificação recebido por sms ou whatsapp"],
    "rating": ["as orientações apresentadas foram claras e úteis para você", "avalie de 1 a 5 estrelas"],
}

QUESTION_CATALOG = [
    ("age", "Age"),
    ("occupation", "Occupation"),
    ("frequency", "Internet-use frequency"),
    ("channels", "Communication channels"),
    ("phishing", "Prior phishing awareness"),
    ("indicators", "Suspicious-message indicators"),
    ("scenario_bank", "Bank-message scenario"),
    ("scenario_family", "Family impersonation scenario"),
    ("scenario_store", "Fake-store scenario"),
    ("scenario_code", "Verification-code scenario"),
    ("rating", "Guidance evaluation"),
]

FREQUENCY_OPTIONS = {
    "Várias vezes ao dia.": "Several times a day",
    "Pelo menos uma vez ao dia.": "At least once a day",
    "Algumas vezes por semana.": "Several times a week",
    "Raramente.": "Rarely",
    "Prefiro não informar.": "Prefer not to say",
}

PHISHING_OPTIONS = {
    "Sim, sei o que significa.": "Yes, I know what it means",
    "Já ouvi falar, mas não sei explicar direito.": "Heard of it, but cannot explain it",
    "Não, nunca tinha ouvido falar.": "No, had never heard of it",
}

CHANNEL_OPTIONS = {
    "WhatsApp": "WhatsApp",
    "SMS ou mensagens de texto": "SMS or text messages",
    "E-mail": "Email",
    "Instagram, Facebook ou outras redes sociais": "Instagram, Facebook or other social media",
    "Sites de compras e outros serviços": "Shopping sites and other services",
    "Não costumo receber ou não me lembro": "Don't receive / don't remember",
}

INDICATOR_OPTIONS = {
    "A mensagem exige uma ação imediata ou ameaça bloquear uma conta.": "Urgent action or account-block threat",
    "O link apresenta um endereço estranho ou diferente do esperado.": "Unusual or unexpected URL",
    "A mensagem pede senha, código de verificação ou dados pessoais.": "Requests password, verification code or personal data",
    "A mensagem oferece um prêmio ou benefício inesperado.": "Unexpected prize or benefit",
    "A mensagem solicita dinheiro com urgência.": "Urgent request for money",
    "Não sei identificar os sinais de uma possível fraude.": "Cannot identify signs of possible fraud",
}
INDICATOR_RED_FLAGS = set(list(INDICATOR_OPTIONS.keys())[:5])
INDICATOR_CANNOT_IDENTIFY = {"Não sei identificar os sinais de uma possível fraude."}

SCENARIOS = {
    "scenario_bank": {
        "label": "Urgent bank-account warning",
        "secure_letter": "C",
        "secure_prefix": "C. Não utilizar o link recebido",
    },
    "scenario_family": {
        "label": "Family-member Pix request",
        "secure_letter": "C",
        "secure_prefix": "C. Confirmar o pedido",
    },
    "scenario_store": {
        "label": "Unfamiliar online store",
        "secure_letter": "C",
        "secure_prefix": "C. Pesquisar a reputação da loja",
    },
    "scenario_code": {
        "label": "Verification-code request",
        "secure_letter": "B",
        "secure_prefix": "B. Não compartilhar o código",
    },
}

# Generic automatic coding only; refine with the optional private occupation map
# when a validated manual coding is available.
OCCUPATION_RULES = [
    (r"estudante|universit|faculdade|aluno", "Student"),
    (r"professor|professora|docente|educa[cç][aã]o|assistente de sala", "Education"),
    (r"empres|aut[oô]nom|empreend|vendedor|vendas|corretor|cons[oó]rcio", "Self-employed, business & sales"),
    (r"servidor|funcion[aá]rio p[uú]blico|bombeiro|militar|m[eé]dico|m[eé]dica|enfermeir|advogad|aposentad|sa[uú]de", "Public service, health & legal"),
    (r"engenheir|software|\bdev\b|desenvolvedor|f[ií]sico|ge[oó]grafo|analista de implanta[cç][aã]o|suporte t[eé]cnico|ti", "IT, engineering & science"),
    (r"administrativ|compras|log[ií]stica|operacional|atendente|servi[cç]os gerais|mec[aâ]nic|fast food|assistente|t[eé]cnico|analista", "Administrative, operations & services"),
]
OCCUPATION_NATURAL_OTHER = "Other / not classified"
OCCUPATION_OTHER_LABEL = "Other"
