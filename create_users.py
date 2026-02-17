import csv
import requests
from datetime import datetime

url = "URL" # Substitua pela URL do seu ambiente
auth = ("USUARIO", "SENHA")  # Substitua por suas credenciais de autenticação

csv_file_path = r'C:\Users\Default\Desktop\usuarios.csv' # Substitua pelo caminho do seu arquivo CSV

with open(csv_file_path, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile, delimiter=';')
    for row in reader:
        codigo = row['codigo']
        nome = row['nome']
        sobrenome = row['sobrenome']
        email = row['email']

        now = datetime.now().isoformat()
        user = {
            "id": codigo,
            "meta": {
                "resourceType": "User",
                "created": now,
                "lastModified": now
            },
            "externalId": codigo,
            "name": {
                "formatted": f"{nome} {sobrenome}",
                "givenName": nome,
                "familyName": sobrenome
            },
            "userName": codigo,
            "emails": [
                {
                    "value": email,
                    "primary": True
                }
            ],
            "active": True,
            "roles": [
                {
                    "value": "DBA_G", # Substitua pelo ID do perfil de acesso desejado
                    "company": "1", # Substitua pelo código da coligada desejada
                    "action": "UpSert"
                }
            ],
            "password": "Senha12345!" # Substitua pela senha desejada
        }

        response = requests.post(url, json=user, auth=auth)

        print(f"Response for user {codigo}: {response.status_code} - {response.text}")