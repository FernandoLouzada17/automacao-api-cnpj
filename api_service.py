import requests
import re

def consultar_cnpj(cnpj: str):
    # Remove pontos, traços e barras
    cnpj_limpo = re.sub(r"\D", "", cnpj)
    
    if len(cnpj_limpo) != 14:
        return None, "CNPJ inválido. Digite exatamente 14 números."

    url = f"https://brasilapi.com.br/api/cnpj/v1/{cnpj_limpo}"
    
    try:
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            dados = response.json()
            empresa = {
                "cnpj": cnpj_limpo,
                "razao_social": dados.get("razao_social", "N/A"),
                "nome_fantasia": dados.get("nome_fantasia") or "Não informado",
                "situacao": dados.get("descricao_situacao_cadastral", "N/A"),
                "uf": dados.get("uf", "N/A"),
                "municipio": dados.get("municipio", "N/A"),
                "cnae_principal": dados.get("cnae_fiscal_descricao", "N/A"),
                "capital_social": dados.get("capital_social", 0.0)
            }
            return empresa, None
        elif response.status_code == 404:
            return None, "CNPJ não encontrado na base da Receita Federal."
        else:
            return None, f"Erro na API (Código {response.status_code}). Tente novamente."
            
    except requests.exceptions.RequestException as e:
        return None, f"Erro de conexão com a API: {e}"