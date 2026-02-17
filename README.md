# Guia de Uso do Script `create_users.py`

Como utilizar o script `create_users.py` para criar usuários via requisições HTTP.

---

## Pré-requisitos

1. **Python 3.x**: Certifique-se de que o Python está instalado em sua máquina.
2. **Bibliotecas Necessárias**: O script utiliza as bibliotecas `csv`, `requests` e `datetime`. A biblioteca `requests` pode ser instalada com o comando:
   ```bash
   pip install requests
   ```
3. **Arquivo CSV**: Um arquivo chamado `usuarios.csv` deve estar presente no mesmo diretório do script ou no caminho especificado no código.

---

## Estrutura do Arquivo CSV

O arquivo `usuarios.csv` deve conter as seguintes colunas, separadas por ponto e vírgula (`;`):

- **codigo**: Identificador único do usuário.
- **nome**: Primeiro nome do usuário.
- **sobrenome**: Sobrenome do usuário.
- **email**: Endereço de e-mail do usuário.

### Exemplo de Conteúdo do CSV
```csv
codigo;nome;sobrenome;email
bernardo;Bernardo;Sozo Fattini;bernardofattini@email.com.br
```

---

## Configuração do Script

Antes de executar o script, você deve configurar os seguintes parâmetros no arquivo `create_users.py`:

1. **URL do Ambiente**:
   Substitua o valor da variável `url` pela URL do ambiente onde os usuários serão criados:
   ```python
   url = "URL"  # Substitua pela URL do seu ambiente
   ```

2. **Credenciais de Autenticação**:
   Substitua `USUARIO` e `SENHA` pelas credenciais de autenticação:
   ```python
   auth = ("USUARIO", "SENHA")  # Substitua por suas credenciais de autenticação
   ```

3. **Caminho do Arquivo CSV**:
   Atualize o caminho do arquivo CSV, se necessário:
   ```python
   csv_file_path = r'C:\Users\Default\Desktop\usuarios.csv'  # Substitua pelo caminho do seu arquivo CSV
   ```

4. **Perfil de Acesso e Coligada**:
   Substitua os valores de `value` e `company` no campo `roles` para refletir o perfil de acesso e a coligada desejados:
   ```python
   "roles": [
       {
           "value": "DBA_G",  # Substitua pelo ID do perfil de acesso desejado
           "company": "1",    # Substitua pelo código da coligada desejada
           "action": "UpSert"
       }
   ]
   ```

5. **Senha Padrão**:
   Substitua `Senha12345!` pela senha padrão desejada:
   ```python
   "password": "Senha12345!"  # Substitua pela senha desejada
   ```

---

## Como Executar o Script

1. Abra um terminal e navegue até o diretório onde o script está localizado, ou, simplesmente execute o arquivo .py com duplo clique.
2. Execute o script com o comando:
   ```bash
   python create_users.py
   ```
3. O script irá processar cada linha do arquivo CSV e enviar uma requisição HTTP para criar o usuário correspondente.
4. Para cada usuário, o script exibirá no terminal o código de resposta da requisição:
   ```
   Response for user bernardo: 201 - Created
   ```

---

## Observações

- Certifique-se de que o arquivo CSV está no formato correto e contém todas as colunas necessárias. Além de necessariamente estar no mesmo diretório do arquivo .py
- Verifique se a URL e as credenciais estão corretas antes de executar o script.
- O script utiliza uma senha padrão para todos os usuários. Considere atualizar as senhas após a criação dos usuários.
