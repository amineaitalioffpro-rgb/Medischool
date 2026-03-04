from flask import Blueprint, render_template, request, redirect, url_for, flash
from db.connection import get_connection
from models.eleve import Eleve

eleves_bp = Blueprint("eleves", __name__, template_folder="../templates")


# ------------------------
# LISTE DES ÉLÈVES
# ------------------------
@eleves_bp.route("/")
def liste_eleves():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM ELEVE")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    eleves = [Eleve(*row) for row in rows]

    return render_template("eleves/list.html", eleves=eleves)


# ------------------------
# AJOUTER UN ÉLÈVE
# ------------------------
@eleves_bp.route("/ajouter", methods=["GET", "POST"])
def ajouter_eleve():
    if request.method == "POST":
        data = (
            request.form.get("nom"),
            request.form.get("prenom"),
            request.form.get("date_naissance"),
            request.form.get("classe"),
            request.form.get("sexe"),
            request.form.get("grp_sanguin"),
            request.form.get("telephone_parent")
        )

        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO ELEVE (nom, prenom, date_naissance, classe, sexe, grp_sanguin, telephone_parent)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, data)
            conn.commit()
            flash("Élève ajouté avec succès.", "success")
        except Exception as e:
            print("Erreur :", e)
            flash("Erreur lors de l'ajout.", "danger")

        return redirect(url_for("eleves.liste_eleves"))

    return render_template("eleves/form.html")



# ------------------------
# DÉTAIL D’UN ÉLÈVE
# ------------------------
@eleves_bp.route("/detail/<int:id_eleve>")
def detail_eleve(id_eleve):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM ELEVE WHERE id_eleve = %s", (id_eleve,))
    row = cur.fetchone()
    cur.close()
    conn.close()

    if row:
        eleve = Eleve(*row)
        return render_template("eleves/detail.html", eleve=eleve)
    else:
        flash("Élève introuvable.", "danger")
        return redirect(url_for("eleves.liste_eleves"))



# ------------------------
# MODIFIER UN ÉLÈVE
# ------------------------
@eleves_bp.route("/modifier/<int:id_eleve>", methods=["GET", "POST"])
def modifier_eleve(id_eleve):
    conn = get_connection()
    cur = conn.cursor()

    if request.method == "POST":
        data = (
            request.form.get("nom"),
            request.form.get("prenom"),
            request.form.get("date_naissance"),
            request.form.get("classe"),
            request.form.get("sexe"),
            request.form.get("grp_sanguin"),
            request.form.get("telephone_parent"),
            id_eleve
        )

        cur.execute("""
            UPDATE ELEVE
            SET nom=%s, prenom=%s, date_naissance=%s, classe=%s, sexe=%s, grp_sanguin=%s, telephone_parent=%s
            WHERE id_eleve=%s
        """, data)
        conn.commit()

        flash("Élève modifié avec succès.", "success")
        return redirect(url_for("eleves.liste_eleves"))

    # Charger l'élève actuel pour remplir le formulaire
    cur.execute("SELECT * FROM ELEVE WHERE id_eleve = %s", (id_eleve,))
    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        flash("Élève introuvable.", "danger")
        return redirect(url_for("eleves.liste_eleves"))

    eleve = Eleve(*row)
    return render_template("eleves/edit.html", eleve=eleve)


# ------------------------
# SUPPRIMER UN ÉLÈVE
# ------------------------
@eleves_bp.route("/supprimer/<int:id_eleve>")
def supprimer_eleve(id_eleve):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM ELEVE WHERE id_eleve = %s", (id_eleve,))
    conn.commit()

    cur.close()
    conn.close()

    flash("Élève supprimé.", "info")
    return redirect(url_for("eleves.liste_eleves"))
