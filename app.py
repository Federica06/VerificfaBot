import requests   
import time       
import threading  

URL = "https://sososisi.isonlab.net" 

class Bot:
    def __init__(self, nome):
        self.nome = nome          
        self.codice_bot = None    
        self.intervallo_ping = 5  

    def login(self):
        dati = requests.get(f"{URL}/api/auth?name={self.nome}").json()
        self.codice_bot = dati["code"]                   
        self.intervallo_ping = dati["pingEverySeconds"]
        print("Codice bot: ", self.codice_bot)
        print("Ping ogni ", self.intervallo_ping, " secondi")

    def spara(self, nome):
        for i in range(10):
            url_sparo = f"{URL}/api/fire"
            parametri = f"?code={self.codice_bot}&target={nome}"
            requests.get(url_sparo + parametri)
        print("Sparato a: ", nome)

    def attacca(self):
        url_giocatori = f"{URL}/api/players?code={self.codice_bot}"
        lista_giocatori = requests.get(url_giocatori).json()
        if "players" not in lista_giocatori:
            return
        for giocatore in lista_giocatori["players"]:
            if giocatore["visible"] and giocatore["name"] != self.nome:
                self.spara(giocatore["name"])

    def ping(self, visibile=True):
        visibilità = "visible"
        if not visibile:
            visibilità = "invisible"
        inizio = time.time()
        url_ping = f"{URL}/api/ping"
        parametri = f"?code={self.codice_bot}&visible={visibilità}"
        risposta = requests.get(url_ping + parametri).json()
        print("Ping inviato, sei", visibilità)
        if not risposta.get("ok"):
            self.login()
            time.sleep(self.intervallo_ping)
            return
        if visibile:
            threading.Thread(target=self.attacca).start()
        durata = time.time() - inizio
        attesa = self.intervallo_ping - durata
        if attesa > 0:
            time.sleep(attesa)

    def avvia(self):
        self.login()              
        time.sleep(self.intervallo_ping)  
        self.ping(False)             
        while True:                   
            self.ping()            

bot = Bot("Fede&Gabri")
bot.avvia()