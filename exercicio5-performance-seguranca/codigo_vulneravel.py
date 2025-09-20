# Exemplo de código com vulnerabilidades para demonstração do Bandit
# ATENÇÃO: Este código contém intencionalmente problemas de segurança para fins educativos

import os
import subprocess
import pickle
import hashlib
import requests
from urllib.parse import quote


# Vulnerabilidade: Uso de assert (B101)
def validar_entrada(valor):
    """
    Função com vulnerabilidade: uso de assert em produção
    """
    assert valor is not None, "Valor não pode ser None"  # Problemático
    assert len(valor) > 0, "Valor não pode ser vazio"     # Problemático
    return True


# Vulnerabilidade: Hardcoded password (B106)
def conectar_banco():
    """
    Função com senha hardcoded - problema de segurança
    """
    PASSWORD = "123456"  # Vulnerabilidade: senha hardcoded
    API_KEY = "sk-1234567890abcdef"  # Vulnerabilidade: chave de API hardcoded
    
    connection_string = f"mysql://user:{PASSWORD}@localhost/db"
    return connection_string


# Vulnerabilidade: SQL Injection potencial (B608)
def buscar_usuario_inseguro(user_id):
    """
    Função com potencial SQL injection
    """
    # Simulação de query insegura
    query = f"SELECT * FROM users WHERE id = {user_id}"  # Vulnerável a SQL injection
    return query


# Vulnerabilidade: Shell injection (B602, B605)
def executar_comando_inseguro(filename):
    """
    Função com vulnerabilidade de shell injection
    """
    # Perigoso: execução de comando com input do usuário
    command = f"ls -la {filename}"
    os.system(command)  # Vulnerabilidade: shell injection
    
    # Também perigoso
    subprocess.call(f"cat {filename}", shell=True)  # Vulnerabilidade


# Vulnerabilidade: Desserialização insegura (B301)
def carregar_dados_inseguro(data):
    """
    Função com desserialização insegura usando pickle
    """
    # Perigoso: pickle pode executar código arbitrário
    dados = pickle.loads(data)  # Vulnerabilidade: desserialização insegura
    return dados


# Vulnerabilidade: Requisições HTTP sem verificação SSL (B501)
def fazer_requisicao_insegura(url):
    """
    Função que faz requisições sem verificar SSL
    """
    # Perigoso: desabilita verificação SSL
    response = requests.get(url, verify=False)  # Vulnerabilidade: SSL não verificado
    return response.text


# Vulnerabilidade: Uso de MD5 para hash (B303)
def gerar_hash_inseguro(password):
    """
    Função que usa MD5 para hash de senha (inseguro)
    """
    # MD5 é considerado inseguro para senhas
    hash_md5 = hashlib.md5(password.encode()).hexdigest()  # Vulnerabilidade
    return hash_md5


# Vulnerabilidade: eval() (B307)
def calcular_expressao_insegura(expressao):
    """
    Função que usa eval() - muito perigoso
    """
    # Extremamente perigoso: pode executar código arbitrário
    resultado = eval(expressao)  # Vulnerabilidade crítica
    return resultado


# Vulnerabilidade: Temporary file sem permissões adequadas (B108)
def criar_arquivo_temporario_inseguro():
    """
    Cria arquivo temporário sem permissões adequadas
    """
    import tempfile
    
    # Perigoso: arquivo temporário sem permissões restritivas
    temp_file = tempfile.mktemp()  # Vulnerabilidade: arquivo temporário inseguro
    return temp_file


# Vulnerabilidade: Try/except muito amplo (B110)
def funcao_com_exception_handling_inseguro():
    """
    Função com tratamento de exceção muito amplo
    """
    try:
        # Código que pode falhar
        resultado = 10 / 0
    except:  # Vulnerabilidade: except muito amplo
        pass  # Vulnerabilidade: suprime todas as exceções
    
    return "OK"


# Vulnerabilidade: Random inseguro para criptografia (B311)
def gerar_token_inseguro():
    """
    Gera token usando random padrão (inseguro para criptografia)
    """
    import random
    
    # Inseguro para propósitos criptográficos
    token = random.randint(100000, 999999)  # Vulnerabilidade: random inseguro
    return str(token)


# Vulnerabilidade: Binding a todas as interfaces (B104)
def iniciar_servidor_inseguro():
    """
    Inicia servidor binding em todas as interfaces
    """
    import socket
    
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Perigoso: bind em todas as interfaces
    server.bind(('0.0.0.0', 8080))  # Vulnerabilidade: binding inseguro
    server.listen(5)
    return server


# CÓDIGO SEGURO PARA COMPARAÇÃO:

def validar_entrada_segura(valor):
    """
    Versão segura da validação
    """
    if valor is None:
        raise ValueError("Valor não pode ser None")
    if len(valor) == 0:
        raise ValueError("Valor não pode ser vazio")
    return True


def conectar_banco_seguro():
    """
    Versão segura da conexão com banco
    """
    # Usa variável de ambiente
    password = os.getenv('DB_PASSWORD')
    if not password:
        raise ValueError("Password não configurado nas variáveis de ambiente")
    
    connection_string = f"mysql://user:{password}@localhost/db"
    return connection_string


def buscar_usuario_seguro(user_id):
    """
    Versão segura da busca de usuário (com prepared statement)
    """
    # Simulação de prepared statement
    query = "SELECT * FROM users WHERE id = ?"
    params = [user_id]
    return query, params


def executar_comando_seguro(filename):
    """
    Versão segura da execução de comando
    """
    # Valida input
    if not filename.replace('_', '').replace('-', '').replace('.', '').isalnum():
        raise ValueError("Nome de arquivo inválido")
    
    # Usa lista ao invés de shell=True
    result = subprocess.run(['ls', '-la', filename], capture_output=True, text=True)
    return result.stdout


def fazer_requisicao_segura(url):
    """
    Versão segura da requisição HTTP
    """
    # Verifica SSL por padrão
    response = requests.get(url, verify=True, timeout=10)
    return response.text


def gerar_hash_seguro(password):
    """
    Versão segura do hash de senha
    """
    import hashlib
    import secrets
    
    # Usa SHA-256 com salt
    salt = secrets.token_hex(16)
    hash_sha256 = hashlib.sha256((password + salt).encode()).hexdigest()
    return f"{salt}:{hash_sha256}"


def gerar_token_seguro():
    """
    Versão segura da geração de token
    """
    import secrets
    
    # Usa secrets para criptografia
    token = secrets.token_urlsafe(32)
    return token


# Função para testar o Bandit
def main():
    """
    Função principal para demonstração
    """
    print("Este arquivo contém vulnerabilidades intencionais para demonstração do Bandit")
    print("Execute: bandit -r codigo_vulneravel.py")
    
    # Exemplos de uso (não execute em produção!)
    try:
        validar_entrada("teste")
        conexao = conectar_banco()
        print(f"Conexão: {conexao}")
    except Exception as e:
        print(f"Erro: {e}")


if __name__ == "__main__":
    main()