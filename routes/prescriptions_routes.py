from flask import Blueprint, render_template, request, redirect, url_for, flash
from db.connection import get_connection
from models.prescription import Prescription

prescriptions_bp = Blueprint("prescriptions", __name__, template_folder="../templates")


# =======================================================
# LISTE
# =======================================================
@prescriptions_bp.route("/")
def liste_prescriptions():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT pr.id_prescription,
               c.id_consultation,
               e.nom, e.prenom,
               pr.instructions
        FROM PRESCRIPTION pr
        JOIN CONSULTATION c ON pr.id_consultation = c.id_consultation
        JOIN ELEVE e ON c.id_eleve = e.id_eleve
    """)
    rows = cur.fetchall()

    cur.close()
    conn.close()
    return render_template("prescriptions/list.html", prescriptions=rows)


# =======================================================
# AJOUT
# =======================================================
@prescriptions_bp.route("/ajouter", methods=["GET", "POST"])
def ajouter_prescription():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT c.id_consultation, e.nom, e.prenom, c.diagnostic
        FROM CONSULTATION c
        JOIN ELEVE e ON c.id_eleve = e.id_eleve
    """)
    consultations = cur.fetchall()

    if request.method == "POST":
        id_consultation = request.form.get("id_consultation")
        instructions = request.form.get("instructions")

        try:
            cur.execute("""
                INSERT INTO PRESCRIPTION (id_consultation, instructions)
                VALUES (%s, %s)
            """, (id_consultation, instructions))

            conn.commit()
            flash("Prescription ajoutée.", "success")

        except Exception as e:
            print("Erreur :", e)
            flash("Erreur lors de l'ajout.", "danger")

        cur.close()
        conn.close()
        return redirect(url_for("prescriptions.liste_prescriptions"))

    cur.close()
    conn.close()
    return render_template("prescriptions/form.html", consultations=consultations)


# =======================================================
# DETAIL
# =======================================================
@prescriptions_bp.route("/detail/<int:id_prescription>")
def detail_prescription(id_prescription):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT pr.id_prescription,
               c.id_consultation,
               e.nom, e.prenom,
               c.diagnostic,
               pr.instructions
        FROM PRESCRIPTION pr
        JOIN CONSULTATION c ON pr.id_consultation = c.id_consultation
        JOIN ELEVE e ON c.id_eleve = e.id_eleve
        WHERE pr.id_prescription = %s
    """, (id_prescription,))

    p = cur.fetchone()

    cur.close()
    conn.close()
    return render_template("prescriptions/detail.html", p=p)


# =======================================================
# SUPPRESSION
# =======================================================
@prescriptions_bp.route("/supprimer/<int:id_prescription>")
def supprimer_prescription(id_prescription):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM PRESCRIPTION WHERE id_prescription = %s", (id_prescription,))
    conn.commit()

    cur.close()
    conn.close()
    flash("Prescription supprimée.", "info")

    return redirect(url_for("prescriptions.liste_prescriptions"))

# =======================================================
# MODIFIER PRESCRIPTION
# =======================================================
@prescriptions_bp.route("/modifier/<int:id_prescription>", methods=["GET", "POST"])
def modifier_prescription(id_prescription):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id_consultation, instructions
        FROM PRESCRIPTION
        WHERE id_prescription = %s
    """, (id_prescription,))
    prescription = cur.fetchone()

    cur.execute("""
        SELECT c.id_consultation, e.nom, e.prenom
        FROM CONSULTATION c
        JOIN ELEVE e ON e.id_eleve = c.id_eleve
    """)
    consultations = cur.fetchall()

    if request.method == "POST":
        id_consultation = request.form.get("id_consultation")
        instructions = request.form.get("instructions")

        cur.execute("""
            UPDATE PRESCRIPTION
            SET id_consultation=%s, instructions=%s
            WHERE id_prescription=%s
        """, (id_consultation, instructions, id_prescription))

        conn.commit()
        cur.close()
        conn.close()

        flash("Prescription modifiée.", "success")
        return redirect(url_for("prescriptions.liste_prescriptions"))

    cur.close()
    conn.close()

    return render_template("prescriptions/modifier.html", p=prescription, id=id_prescription,
                           consultations=consultations)
