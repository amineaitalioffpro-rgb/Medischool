from flask import Blueprint, render_template, request, redirect, url_for, flash
from db.connection import get_connection
from models.dossier_medical import DossierMedical

dossiers_bp = Blueprint("dossiers", __name__, template_folder="../templates")

# ==========================================================
# LISTE
# ==========================================================
@dossiers_bp.route("/")
def liste_dossiers():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT d.id_dossier, e.nom, e.prenom, d.antecedents, d.allergies, d.note_medicale
        FROM DOSSIER_MEDICAL d
        JOIN ELEVE e ON d.id_eleve = e.id_eleve
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return render_template("dossiers/list.html", dossiers=rows)

# ==========================================================
# AJOUTER
# ==========================================================
@dossiers_bp.route("/ajouter", methods=["GET", "POST"])
def ajouter_dossier():

    conn = get_connection()
    cur = conn.cursor()

    # Charger la liste des élèves pour le select
    cur.execute("SELECT id_eleve, nom, prenom FROM ELEVE")
    eleves = cur.fetchall()

    if request.method == "POST":
        id_eleve = request.form.get("id_eleve")
        antecedents = request.form.get("antecedents")
        allergies = request.form.get("allergies")
        note = request.form.get("note_medicale")

        try:
            cur.execute("""
                INSERT INTO DOSSIER_MEDICAL (id_eleve, antecedents, allergies, note_medicale)
                VALUES (%s, %s, %s, %s)
            """, (id_eleve, antecedents, allergies, note))
            conn.commit()
            flash("Dossier médical ajouté.", "success")
        except Exception as e:
            print("Erreur :", e)
            flash("Erreur lors de l’ajout.", "danger")

        cur.close()
        conn.close()
        return redirect(url_for("dossiers.liste_dossiers"))

    cur.close()
    conn.close()

    return render_template("dossiers/form.html", eleves=eleves)

# ==========================================================
# DÉTAIL
# ==========================================================
@dossiers_bp.route("/detail/<int:id_dossier>")
def detail_dossier(id_dossier):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT d.id_dossier, e.nom, e.prenom, d.antecedents, d.allergies, d.note_medicale
        FROM DOSSIER_MEDICAL d 
        JOIN ELEVE e ON d.id_eleve = e.id_eleve
        WHERE d.id_dossier = %s
    """, (id_dossier,))

    dossier = cur.fetchone()
    cur.close()
    conn.close()

    return render_template("dossiers/detail.html", dossier=dossier)

# ==========================================================
# SUPPRIMER
# ==========================================================
@dossiers_bp.route("/supprimer/<int:id_dossier>")
def supprimer_dossier(id_dossier):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM DOSSIER_MEDICAL WHERE id_dossier = %s", (id_dossier,))
    conn.commit()
    cur.close()
    conn.close()

    flash("Dossier supprimé.", "info")
    return redirect(url_for("dossiers.liste_dossiers"))

# =======================================================
# MODIFIER DOSSIER MÉDICAL
# =======================================================
@dossiers_bp.route("/modifier/<int:id_dossier>", methods=["GET", "POST"])
def modifier_dossier(id_dossier):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id_eleve, antecedents, allergies, note_medicale
        FROM DOSSIER_MEDICAL
        WHERE id_dossier = %s
    """, (id_dossier,))
    dossier = cur.fetchone()

    cur.execute("SELECT id_eleve, nom, prenom FROM ELEVE")
    eleves = cur.fetchall()

    if request.method == "POST":
        id_eleve = request.form.get("id_eleve")
        antecedents = request.form.get("antecedents")
        allergies = request.form.get("allergies")
        note = request.form.get("note_medicale")

        cur.execute("""
            UPDATE DOSSIER_MEDICAL
            SET id_eleve=%s, antecedents=%s, allergies=%s, note_medicale=%s
            WHERE id_dossier=%s
        """, (id_eleve, antecedents, allergies, note, id_dossier))

        conn.commit()
        cur.close()
        conn.close()

        flash("Dossier médical modifié.", "success")
        return redirect(url_for("dossiers.liste_dossiers"))

    cur.close()
    conn.close()
    return render_template("dossiers/modifier.html", d=dossier, id=id_dossier, eleves=eleves)
