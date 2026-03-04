class Consultation:
    def __init__(self, id_consultation, id_eleve, id_personnel, date_consultation,
                 motif, diagnostic, tension, temperature):
        self.id_consultation = id_consultation
        self.id_eleve = id_eleve
        self.id_personnel = id_personnel
        self.date_consultation = date_consultation
        self.motif = motif
        self.diagnostic = diagnostic
        self.tension = tension
        self.temperature = temperature
