import json
from cryptography.fernet import Fernet

# 3. CRIPTOGRAFIA
def criptografar_json(dados, cipher):
    # Passo A: Converter dicionário para String JSON
    json_str = json.dumps(dados)
    
    # Passo B: Converter String para Bytes e Criptografar
    # O método encrypt espera bytes, por isso usamos .encode('utf-8')
    dados_criptografados = cipher.encrypt(json_str.encode('utf-8'))
    
    return dados_criptografados

# 4. DESCRIPTOGRAFIA
def descriptografar_json(dados_criptografados, cipher):
    # Passo A: Descriptografar (retorna bytes)
    dados_bytes = cipher.decrypt(dados_criptografados)
    
    # Passo B: Decodificar bytes para string e carregar como JSON
    json_str = dados_bytes.decode('utf-8')
    return json.loads(json_str)

# --- TESTANDO O FLUXO ---

# 1. GERAÇÃO DA CHAVE
#altere a chave para uma fixa, mas deve ser convertida em bytes
#key = b'SuaChaveFixaAqui1234567890123456'
key = Fernet.generate_key()

#classe para criptografia e descriptografia
cipher_suite = Fernet(key)


#nome do arquivo JSON com dados sensíveis
arquivo_json = 'teste.json'

# 2. SEUS DADOS (Dicionário Python)
with open(arquivo_json, 'r', encoding='utf-8') as arquivo:
    dados_sensiveis = json.load(arquivo)
    
# Criptografando
blob_seguro = criptografar_json(dados_sensiveis, cipher_suite)
print(f"Dados Criptografados (Bytes):\n{blob_seguro}\n")

# Simulando envio ou armazenamento...
# ...

# Descriptografando
dados_recuperados = descriptografar_json(blob_seguro, cipher_suite)
print(f"Dados Recuperados (Dict):\n{dados_recuperados}")

# Verificando se o tipo voltou a ser dict
print(f"\nTipo do objeto recuperado: {type(dados_recuperados)}")

print(f"\nChave usada para criptografia/descriptografia: {key.decode('utf-8')}")