from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException
import getpass

# --- Configurações do Novo Usuário ---
NOVO_USUARIO = "israel"
PRIVILEGE_LEVEL = 15

def configurar_switch(ip, usuario_ssh, senha_ssh, senha_novo_usuario_param):
    """
    Aplica a configuração de criação de usuário em um único switch.
    """
    try:
        print(f"\n--- Iniciando configuração no switch: {ip} ---")

        # Define o comando de configuração com o algoritmo Type 9 (scrypt)
        comando_config = f"username {NOVO_USUARIO} privilege {PRIVILEGE_LEVEL} algorithm-type scrypt secret {senha_novo_usuario_param}"

        device_config = {
            "host": ip,
            "username": usuario_ssh,
            "password": senha_ssh,
            "device_type": "cisco_ios", # Plataforma padrão para este script
        }

        print(f"Conectando a {ip} via SSH...")
        with ConnectHandler(**device_config) as conexao:
            conexao.enable()
            print("Conexão estabelecida e modo privilegiado acessado.")

            print("\nEnviando comando para criar novo usuário...")
            # Usamos send_config_set para comandos de configuração
            saida_config = conexao.send_config_set([comando_config])
            print(f"[Resposta do Switch]:\n{saida_config}")

            print("\nSalvando a configuração...")
            saida_exec = conexao.send_command("write memory", read_timeout=20)
            print(f"[Resposta do Switch]:\n{saida_exec}")

        print(f"\n✅ Configuração concluída com sucesso em {ip}!")
        print(f"Verifique o novo usuário com: 'show run | include username {NOVO_USUARIO}'")

    except (NetmikoTimeoutException, NetmikoAuthenticationException) as e:
        print(f"❌ Falha na conexão ou autenticação com {ip}: {e}")
    except Exception as e:
        print(f"❌ Erro inesperado no switch {ip}: {e}")

# --- Execução Principal ---
if __name__ == "__main__":
    print("=== FERRAMENTA DE CRIAÇÃO DE USUÁRIO (Versão Simplificada) ===")

    # 1. Solicita o IP do alvo
    ip_alvo = input("Digite o IP do switch que deseja configurar: ").strip()

    # 2. Solicita o usuário e senha de acesso ao switch
    usuario_ssh_acesso = input("Digite o usuário SSH para acesso ao switch: ").strip()
    senha_ssh_acesso = getpass.getpass("Digite a senha SSH para acesso: ")

    # 3. Solicita a senha para o NOVO usuário que será criado
    senha_para_novo_usuario = getpass.getpass(f"Defina a senha para o novo usuário '{NOVO_USUARIO}': ")

    # 4. Chama a função para executar a automação
    if ip_alvo and usuario_ssh_acesso and senha_ssh_acesso and senha_para_novo_usuario:
        configurar_switch(ip_alvo, usuario_ssh_acesso, senha_ssh_acesso, senha_para_novo_usuario)
    else:
        print("\nOperação cancelada. Todas as informações são necessárias.")

    print("\n=== Operação Finalizada ===")