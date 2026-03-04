from flask import Blueprint, render_template, request, redirect, url_for, flash
from db.connection import get_connection
from models.vaccination import Vaccination

vaccinations_bp = Blueprint("vaccinations", __name__, template_folder="../templates")

# =======================================================
# LISTE
# =======================================================
@vaccinations_bp.route("/")
def liste_vaccinations():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT v.id_vaccination,
               e.nom, e.prenom,
               p.nom, p.prenom,
               v.nom_vaccin, v.date_vaccin, v.rappel_necessaire
        FROM VACCINATION v
        JOIN ELEVE e ON v.id_eleve = e.id_eleve
        JOIN PERSONNEL_MEDICAL p ON v.id_personnel = p.id_personnel
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("vaccinations/list.html", vaccinations=rows)


# =======================================================
# AJOUT
# =======================================================
@vaccinations_bp.route("/ajouter", methods=["GET", "POST"])
def ajouter_vaccination():
    conn = get_connection()
    cur = conn.cursor()

    # Élèves
    cur.execute("SELECT id_eleve, nom, prenom FROM ELEVE")
    eleves = cur.fetchall()

    # Personnel médical
    cur.execute("SELECT id_personnel, nom, prenom FROM PERSONNEL_MEDICAL")
    personnels = cur.fetchall()

    if request.method == "POST":
        id_eleve = request.form.get("id_eleve")
        id_personnel = request.form.get("id_personnel")
        nom_vaccin = request.form.get("nom_vaccin")
        date_vaccin = request.form.get("date_vaccin")
        rappel = request.form.get("rappel_necessaire")

        try:
            cur.execute("""
                INSERT INTO VACCINATION (id_eleve, id_personnel, nom_vaccin, date_vaccin, rappel_necessaire)
                VALUES (%s, %s, %s, %s, %s)
            """, (id_eleve, id_personnel, nom_vaccin, date_vaccin, rappel))

            conn.commit()
            flash("Vaccination ajoutée.", "success")

        except Exception as e:
            print("Erreur :", e)
            flash("Erreur lors de l’ajout.", "danger")

        cur.close()
        conn.close()

        return redirect(url_for("vaccinations.liste_vaccinations"))

    cur.close()
    conn.close()

    return render_template("vaccinations/form.html", eleves=eleves, personnels=personnels)


# =======================================================
# DETAIL
# =======================================================
@vaccinations_bp.route("/detail/<int:id_vaccination>")
def detail_vaccination(id_vaccination):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT v.id_vaccination,
               e.nom, e.prenom,
               p.nom, p.prenom,
               v.nom_vaccin, v.date_vaccin, v.rappel_necessaire
        FROM VACCINATION v
        JOIN ELEVE e ON v.id_eleve = e.id_eleve
        JOIN PERSONNEL_MEDICAL p ON v.id_personnel = p.id_personnel
        WHERE v.id_vaccination = %s
    """, (id_vaccination,))

    v = cur.fetchone()

    cur.close()
    conn.close()

    return render_template("vaccinations/detail.html", v=v)


# =======================================================
# SUPPRESSION
# =======================================================
@vaccinations_bp.route("/supprimer/<int:id_vaccination>")
def supprimer_vaccination(id_vaccination):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM VACCINATION WHERE id_vaccination = %s", (id_vaccination,))
    conn.commit()

    cur.close()
    conn.close()

    flash("Vaccination supprimée.", "info")
    return redirect(url_for("vaccinations.liste_vaccinations"))
# =======================================================
# MODIFIER
# =======================================================
@vaccinations_bp.route("/modifier/<int:id_vaccination>", methods=["GET", "POST"])
def modifier_vaccination(id_vaccination):
    conn = get_connection()
    cur = conn.cursor()

    # Charger la vaccination
    cur.execute("""
        SELECT id_eleve, id_personnel, nom_vaccin, date_vaccin, rappel_necessaire
        FROM VACCINATION
        WHERE id_vaccination = %s
    """, (id_vaccination,))
    vaccination = cur.fetchone()

    # Charger les élèves
    cur.execute("SELECT id_eleve, nom, prenom FROM ELEVE")
    eleves = cur.fetchall()

    # Charger le personnel
    cur.execute("SELECT id_personnel, nom, prenom FROM PERSONNEL_MEDICAL")
    personnels = cur.fetchall()

    if request.method == "POST":
        id_eleve = request.form.get("id_eleve")
        id_personnel = request.form.get("id_personnel")
        nom_vaccin = request.form.get("nom_vaccin")
        date_vaccin = request.form.get("date_vaccin")
        rappel = request.form.get("rappel_necessaire")

        cur.execute("""
            UPDATE VACCINATION
            SET id_eleve=%s, id_personnel=%s, nom_vaccin=%s, date_vaccin=%s, rappel_necessaire=%s
            WHERE id_vaccination=%s
        """, (id_eleve, id_personnel, nom_vaccin, date_vaccin, rappel, id_vaccination))

        conn.commit()
        cur.close()
        conn.close()

        flash("Vaccination modifiée.", "success")
        return redirect(url_for("vaccinations.liste_vaccinations"))

    cur.close()
    conn.close()
    return render_template("vaccinations/modifier.html",
                           vaccination=vaccination,
                           eleves=eleves,
                           personnels=personnels,
                           id=id_vaccination)
