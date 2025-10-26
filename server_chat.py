
import  socket
from colorama import just_fix_windows_console
just_fix_windows_console()
from colorama import Fore,Back,Style
from datetime import datetime
import  time

HOST="127.0.0.1"
PORT=65433

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen()
    print("Servidor escuchando en {}:{}".format(HOST, PORT))

    conn, addr = server.accept()
    print("Conectado con {}".format(addr))

    with conn:
        while True:
            data = conn.recv(2048)
            if not data:
                break
            mensaje_cliente = data.decode()
            print("{}Cliente dice: {}{}".format(Fore.BLUE, mensaje_cliente, Style.RESET_ALL))
            respuesta=""
            # Si el cliente dice "adios", servidor responde "hasta luego" y cierra
            if mensaje_cliente.lower() == "adios":
                respuesta = "hasta luego"
                conn.sendall(respuesta.encode())
                break
            elif "hoy" in mensaje_cliente.lower():
                fecha = datetime.now()
                respuesta=fecha.strftime("%d/%m/%Y") 
            elif "python" in mensaje_cliente.lower():
                respuesta ="""
                                El lenguaje de programación Python fue creado
                                por Guido van Rossum, un ingeniero de software
                                nacido en 1956 en Haarlem, Países Bajos. Lo desarrolló en 1989
                                mientras trabajaba en el CWI (Centrum Wiskunde & Informatica),
                                con la idea de crear un lenguaje fácil de leer, potente
                                y adecuado para principiantes. Su nombre proviene del grupo
                                cómico británico “Monty Python”, no del animal. La primera versión
                                pública apareció en 1991, y desde entonces Python se ha convertido
                                en uno de los lenguajes más usados del mundo por su sintaxis sencilla,
                                versatilidad y gran comunidad. Guido fue durante muchos años el líder
                                del proyecto (conocido como el Benevolent Dictator For Life)
                                y ha trabajado en empresas como Google, Dropbox y Microsoft,
                                dejando un legado enorme en el mundo de la programación.
                            """

            else:
                # Servidor escribe su mensaje DE FORMA MANUAL 
                respuesta = input("Escribe aqui ->: ")
                
            conn.sendall(respuesta.encode())


            if respuesta.lower() == "adios":
                break



    
    


