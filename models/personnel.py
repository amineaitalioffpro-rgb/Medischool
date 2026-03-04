# models/personnel.py

class Personnel:
    def __init__(self, id_personnel, nom, prenom, grade, telephone, email):
        self.id_personnel = id_personnel
        self.nom = nom
        self.prenom = prenom
        self.grade = grade
        self.telephone = telephone
        self.email = email
