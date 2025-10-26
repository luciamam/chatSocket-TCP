import socket
from colorama import just_fix_windows_console
just_fix_windows_console()
from colorama import Fore,Back,Style
from datetime import datetime
import time

HOST="127.0.0.1"
PORT=65433

respuesta=""

print("{}**** Vas a comunicarte con un  chatSocket ***** :{}".format(Fore.BLUE, Style.RESET_ALL))

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    print("Conectado al servidor {}:{}".format(HOST, PORT))

    while True:
        
        mensaje = input("Escribe aqui ->: ")
        client.sendall(mensaje.encode())  #envio mensaje      como un tcp envio y espero la respuesta del servidor 
        respuesta = client.recv(2048).decode() #recibo mensaje del server
        if mensaje.lower() == "adios":
            print("{}Servidor dice: {}{}".format(Fore.GREEN, respuesta, Style.RESET_ALL))
            break
        elif "python" in mensaje.lower():
            print(Fore.YELLOW + "El servidor esta consultando ..." + Style.RESET_ALL)
            time.sleep(2)
            print("{}Servidor dice: {}{}".format(Fore.GREEN, respuesta, Style.RESET_ALL))
        else:
            print("{}Servidor dice: {}{}".format(Fore.GREEN, respuesta, Style.RESET_ALL))
        
        if respuesta.lower()=="adios":
            break 



