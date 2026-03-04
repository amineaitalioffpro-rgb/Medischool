from flask import Blueprint, render_template, request, redirect, url_for, flash
from db.connection import get_connection
from models.personnel import Personnel

personnel_bp = Blueprint("personnel", __name__, template_folder="../templates")

@personnel_bp.route("/")
def liste_personnel():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM PERSONNEL_MEDICAL")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    personnels = [Personnel(*row) for row in rows]
    return render_template("personnel/list.html", personnels=personnels)

@personnel_bp.route("/ajouter", methods=["GET", "POST"])
def ajouter_personnel():
    if request.method == "POST":
        nom = request.form.get("nom")
        prenom = request.form.get("prenom")
        grade = request.form.get("grade")
        telephone = request.form.get("telephone")
        email = request.form.get("email")

        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO PERSONNEL_MEDICAL (nom, prenom, grade, telephone, email)
                VALUES (%s, %s, %s, %s, %s)
            """, (nom, prenom, grade, telephone, email))
            conn.commit()
            cur.close()
            conn.close()
            flash("Personnel ajouté avec succès.", "success")
        except Exception as e:
            print("Erreur ajout personnel :", e)
            flash("Erreur lors de l'ajout.", "danger")
        return redirect(url_for("personnel.liste_personnel"))

    return render_template("personnel/form.html")

@personnel_bp.route("/modifier/<int:id_personnel>", methods=["GET", "POST"])
def modifier_personnel(id_personnel):
    conn = get_connection()
    cur = conn.cursor()
    if request.method == "POST":
        nom = request.form.get("nom")
        prenom = request.form.get("prenom")
        grade = request.form.get("grade")
        telephone = request.form.get("telephone")
        email = request.form.get("email")

        cur.execute("""
            UPDATE PERSONNEL_MEDICAL
            SET nom=%s, prenom=%s, grade=%s, telephone=%s, email=%s
            WHERE id_personnel=%s
        """, (nom, prenom, grade, telephone, email, id_personnel))
        conn.commit()
        cur.close()
        conn.close()
        flash("Personnel modifié.", "success")
        return redirect(url_for("personnel.liste_personnel"))

    # GET — charger les données existantes
    cur.execute("SELECT * FROM PERSONNEL_MEDICAL WHERE id_personnel = %s", (id_personnel,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    if not row:
        flash("Personnel non trouvé.", "danger")
        return redirect(url_for("personnel.liste_personnel"))

    pers = Personnel(*row)
    return render_template("personnel/edit.html", personnel=pers)

@personnel_bp.route("/supprimer/<int:id_personnel>")
def supprimer_personnel(id_personnel):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM PERSONNEL_MEDICAL WHERE id_personnel = %s", (id_personnel,))
    conn.commit()
    cur.close()
    conn.close()
    flash("Personnel supprimé.", "info")
    return redirect(url_for("personnel.liste_personnel"))
