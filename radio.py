def localizar(faixas, codigo):
        print("Busca por código. Confira o dicionário completo em dados.py.")
        for codigo in ("D8", "B2", "Z9"):
            try:
                print(codigo, "->", localizar((faixas), codigo))
            except Exception as falha:
                print("Falha na busca:", type(falha).__name__, falha) 
        
        return None


def minutos_restantes(faixas, esperado):
    if "tocada" in faixas == False:
    try:
           print(f"  Minutos: esperado {esperado} | obtido {minutos_restantes(faixas)!r}")
    except Exception as falha:
        print("  Falha no cálculo:", type(falha).__name__, falha)

    return len(faixas)


def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    return "pendente"


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
#
# 2. Total após o primeiro envio e motivo:
#
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
#
