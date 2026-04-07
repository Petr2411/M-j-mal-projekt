class Uzivatel:
    def __init__(self, jmeno, vek, email):
        self.jmeno = jmeno
        self.vek = vek
        self.email = email

    def zobraz_info(self):
        print(f"Jméno: {self.jmeno}, Věk: {self.vek}, Email: {self.email}")

    def zmen_email(self, novy_email):
        self.email = novy_email

    def je_plnolety(self):
        return self.vek >= 18