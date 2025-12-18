import serial
import csv
from datetime import datetime

# Inicialização da conexão serial (ajuste 'COM4' e baud rate se necessário, dependendo da entrada do computador)
ser = serial.Serial('COM4', 9600)
arquivo_dados = 'dados_usuario.csv'
arquivo_log = 'batedor_de_pontos.csv'

# Carrega o codigo hex para mapear o nome
def load_dados_usuario(filename):
    dados_usuario = {}
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            dados_usuario[row['hex_code']] = row['name']
    return dados_usuario

# Salva dados na planilha (ex., nome da pessoa, codigo hex, data e hora)
def save_log(hex_code, name):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(arquivo_log, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([hex_code, name, timestamp])
    print(f"Logado por {name} ({hex_code}) em {timestamp}")

# Cadastra nome no cartão, se for novo
def cadastro(hex_code, name):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(arquivo_dados, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([hex_code, name])
    with open(arquivo_log, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([hex_code, name, timestamp])
    print(f"{name} cadastrado com sucesso no cartão {hex_code}")
    print(f"Logado por {name} ({hex_code}) em {timestamp}")

# Loop principal para ler Dados do arduíno e processar
dados_usuario = load_dados_usuario(arquivo_dados)
print("(Batedor de Pontos) Pronto para escanear...")

try:
    while True:
        arquivo_dados = 'dados_usuario.csv'
        arquivo_log = 'batedor_de_pontos.csv'
        if ser.in_waiting > 0:
            hex_code = ser.readline().decode('utf-8').strip()
            if hex_code in dados_usuario:
                name = dados_usuario[hex_code]
                save_log(hex_code, name)
            elif(hex_code != ""):
                comando = input(f"Cartão desconhecido: {hex_code}. Deseja fazer cadastro? (s/n)\n> ")
                if comando in ['s', 'S', 'sim', 'y', 'Y']:
                    name = input("Insira o nome completo para cadastrar neste cartão: ")
                    cadastro(hex_code, name)
                else:
                    print("(Batedor de Pontos) Pronto para escanear...")
except KeyboardInterrupt:
    print("Parando o sistema.")
finally:
    ser.close()