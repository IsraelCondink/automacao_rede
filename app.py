from netmiko import ConnectHandler
import yaml
from getpass import getpass

with open('inventario.yml', 'r') as file:
    dispositivos = yaml.safe_load(file)

username = input("Digite o usuário SSH: ")
password = getpass("Digite a senha SSH: ")

for dispositivo in dispositivos:
    print(f"\n----- Conectando ao dispositivo: {dispositivo['host']} -----")

    dispositivo['device_type'] = dispositivo.pop('platform') 
    dispositivo['username'] = username
    dispositivo['password'] = password

    try:
        with ConnectHandler(**dispositivo) as net_connect:
            output = net_connect.send_command('show version')
            print(output)
            print(f"----- Desconectado de {dispositivo['host']} -----")
    except Exception as e:
        print(f"!!! Falha ao conectar em {dispositivo['host']}: {e}")