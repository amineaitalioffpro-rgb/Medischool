from flask import Blueprint, render_template, request, redirect, url_for, flash
from db.connection import get_connection
from models.consultation import Consultation

consultations_bp = Blueprint("consultations", __name__, template_folder="../templates")

# =======================================================
# LISTE
# =======================================================
@consultations_bp.route("/")
def liste_consultations():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT c.id_consultation,
               e.nom, e.prenom,
               p.nom, p.prenom,
               c.date_consultation,
               c.motif,
               c.diagnostic,
               c.tension,
               c.temperature
        FROM CONSULTATION c
        JOIN ELEVE e ON c.id_eleve = e.id_eleve
        JOIN PERSONNEL_MEDICAL p ON c.id_personnel = p.id_personnel
        ORDER BY c.date_consultation DESC
    """)
    
    rows = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("consultations/list.html", consultations=rows)


# =======================================================
# AJOUTER
# =======================================================
@consultations_bp.route("/ajouter", methods=["GET", "POST"])
def ajouter_consultation():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id_eleve, nom, prenom FROM ELEVE")
    eleves = cur.fetchall()

    cur.execute("SELECT id_personnel, nom, prenom FROM PERSONNEL_MEDICAL")
    personnels = cur.fetchall()

    if request.method == "POST":
        id_eleve = request.form.get("id_eleve")
        id_personnel = request.form.get("id_personnel")
        date = request.form.get("date_consultation")
        motif = request.form.get("motif")
        diagnostic = request.form.get("diagnostic")
        tension = request.form.get("tension")
        temperature = request.form.get("temperature")

        try:
            cur.execute("""
                INSERT INTO CONSULTATION (id_eleve, id_personnel, date_consultation, motif, diagnostic, tension, temperature)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (id_eleve, id_personnel, date, motif, diagnostic, tension, temperature))

            conn.commit()
            flash("Consultation ajoutée.", "success")
        except Exception as e:
            print("Erreur:", e)
            flash("Erreur lors de l'ajout.", "danger")

        cur.close()
        conn.close()
        return redirect(url_for("consultations.liste_consultations"))

    cur.close()
    conn.close()

    return render_template("consultations/form.html", eleves=eleves, personnels=personnels)


# =======================================================
# DÉTAIL
# =======================================================
@consultations_bp.route("/detail/<int:id_consultation>")
def detail_consultation(id_consultation):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT c.id_consultation,
               e.nom, e.prenom,
               p.nom, p.prenom,
               c.date_consultation,
               c.motif,
               c.diagnostic,
               c.tension,
               c.temperature
        FROM CONSULTATION c
        JOIN ELEVE e ON c.id_eleve = e.id_eleve
        JOIN PERSONNEL_MEDICAL p ON c.id_personnel = p.id_personnel
        WHERE c.id_consultation = %s
    """, (id_consultation,))
    
    c = cur.fetchone()

    cur.close()
    conn.close()

    return render_template("consultations/detail.html", c=c)


# =======================================================
# SUPPRIMER
# =======================================================
@consultations_bp.route("/supprimer/<int:id_consultation>")
def supprimer_consultation(id_consultation):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM CONSULTATION WHERE id_consultation = %s", (id_consultation,))
    conn.commit()

    cur.close()
    conn.close()

    flash("Consultation supprimée.", "info")
    return redirect(url_for("consultations.liste_consultations"))
# =======================================================
# MODIFIER CONSULTATION
# =======================================================
@consultations_bp.route("/modifier/<int:id_consultation>", methods=["GET", "POST"])
def modifier_consultation(id_consultation):
    conn = get_connection()
    cur = conn.cursor()

    # Charger la consultation
    cur.execute("""
        SELECT id_eleve, id_personnel, date_consultation, motif, diagnostic, tension, temperature
        FROM CONSULTATION
        WHERE id_consultation = %s
    """, (id_consultation,))
    consultation = cur.fetchone()

    # Charger élèves + personnel
    cur.execute("SELECT id_eleve, nom, prenom FROM ELEVE")
    eleves = cur.fetchall()

    cur.execute("SELECT id_personnel, nom, prenom FROM PERSONNEL_MEDICAL")
    personnels = cur.fetchall()

    if request.method == "POST":
        id_eleve = request.form.get("id_eleve")
        id_personnel = request.form.get("id_personnel")
        date_consultation = request.form.get("date_consultation")
        motif = request.form.get("motif")
        diagnostic = request.form.get("diagnostic")
        tension = request.form.get("tension")
        temperature = request.form.get("temperature")

        cur.execute("""
            UPDATE CONSULTATION
            SET id_eleve=%s, id_personnel=%s, date_consultation=%s, motif=%s,
                diagnostic=%s, tension=%s, temperature=%s
            WHERE id_consultation=%s
        """, (id_eleve, id_personnel, date_consultation, motif, diagnostic, tension, temperature, id_consultation))

        conn.commit()
        cur.close()
        conn.close()

        flash("Consultation mise à jour.", "success")
        return redirect(url_for("consultations.liste_consultations"))

    cur.close()
    conn.close()
    return render_template("consultations/modifier.html", c=consultation, id=id_consultation,
                           eleves=eleves, personnels=personnels)
