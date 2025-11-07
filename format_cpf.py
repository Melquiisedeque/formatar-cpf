# format_cpf.py
import re
from typing import List

# Compila regex uma vez só (melhor desempenho)
NON_DIGITS_RE = re.compile(r"\D")
CPF_11_DIGITS_RE = re.compile(r"\b(\d{3})[\.\s-]?(\d{3})[\.\s-]?(\d{3})[\.\s-]?(\d{2})\b")

def clean_cpf(value: str | None) -> str:
    """
    Remove tudo que não for número (0-9).
    Exemplo:
      "123.456.789-09" -> "12345678909"
    """
    if not value:
        return ""
    return NON_DIGITS_RE.sub("", value)

def normalize_cpf_strict(value: str | None) -> str:
    """
    Retorna o CPF apenas se tiver 11 dígitos, senão retorna vazio.
    """
    digits = clean_cpf(value)
    return digits if len(digits) == 11 else ""

def mask_cpf(cpf_digits: str) -> str:
    """
    Aplica máscara 000.000.000-00 se o CPF tiver 11 dígitos.
    """
    cpf = normalize_cpf_strict(cpf_digits)
    if not cpf:
        return ""
    return f"{cpf[0:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:11]}"

def extract_cpfs(text: str) -> List[str]:
    """
    Extrai todos os CPFs válidos de um texto, em qualquer formato.
    """
    return [clean_cpf("".join(m)) for m in CPF_11_DIGITS_RE.findall(text)]

if __name__ == "__main__":
    cpf_input = input("Digite o CPF (com pontos, traços ou espaços): ")
    cpf_limpo = clean_cpf(cpf_input)
    cpf_formatado = mask_cpf(cpf_input)
    
    print(f"\nCPF limpo: {cpf_limpo}")
    print(f"CPF formatado: {cpf_formatado}")

