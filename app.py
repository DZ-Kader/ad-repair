"""
AD Repair Pro - Flask Web App
"""
from flask import Flask, jsonify, render_template
import time, random, platform

app = Flask(__name__)

OBJECTS = [
    {"type": "Utilisateur", "nom": "Administrateur",   "statut": "Actif",                  "date": "2025-12-01"},
    {"type": "Utilisateur", "nom": "jean.dupont",       "statut": "Actif",                  "date": "2026-01-15"},
    {"type": "Utilisateur", "nom": "marie.martin",      "statut": "Désactivé",              "date": "2025-09-20"},
    {"type": "Utilisateur", "nom": "paul.durand",       "statut": "Supprimé - Récupérable", "date": "2025-06-10"},
    {"type": "Utilisateur", "nom": "svc_backup",        "statut": "Actif",                  "date": "2025-11-30"},
    {"type": "Groupe",      "nom": "Domain Admins",     "statut": "Actif",                  "date": "2025-12-05"},
    {"type": "Groupe",      "nom": "IT-Support",        "statut": "Actif",                  "date": "2026-02-01"},
    {"type": "Groupe",      "nom": "Finance-Users",     "statut": "Supprimé - Récupérable", "date": "2025-04-12"},
    {"type": "Ordinateur",  "nom": "DC01",              "statut": "Actif",                  "date": "2026-01-20"},
    {"type": "Ordinateur",  "nom": "SRV-FILE01",        "statut": "Actif",                  "date": "2026-01-18"},
    {"type": "Ordinateur",  "nom": "PC-COMPTA-01",      "statut": "Inactif",                "date": "2024-11-30"},
    {"type": "Unité Org.",  "nom": "IT",                "statut": "Actif",                  "date": "2025-08-15"},
    {"type": "Unité Org.",  "nom": "Finance",           "statut": "Actif",                  "date": "2025-07-22"},
    {"type": "Unité Org.",  "nom": "Anciens-Employes",  "statut": "Supprimé - Récupérable", "date": "2023-12-01"},
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/analyse")
def analyse():
    time.sleep(0.3)
    recovered = [o for o in OBJECTS if "Récupérable" in o["statut"]]
    return jsonify({
        "ok": True,
        "integrity": "Intègre",
        "pages_checked": random.randint(10000, 13000),
        "bad_pages": 0,
        "version": "10.0 (Windows Server 2019)",
        "objects": OBJECTS,
        "total": len(OBJECTS),
        "recoverable": len(recovered),
        "size_mb": 42.3,
        "platform": platform.system(),
    })

@app.route("/api/repair")
def repair():
    time.sleep(0.4)
    return jsonify({"ok": True, "message": "Réparation terminée avec succès (simulation)."})

@app.route("/api/defrag")
def defrag():
    time.sleep(0.3)
    return jsonify({"ok": True, "message": "Défragmentation terminée avec succès (simulation)."})

@app.route("/api/backup")
def backup():
    time.sleep(0.2)
    return jsonify({"ok": True, "message": "Sauvegarde créée : ntds_backup.dit.bak"})

@app.route("/api/export/<fmt>")
def export(fmt):
    if fmt == "csv":
        lines = ["Type,Nom,Statut,Date"] + [f"{o['type']},{o['nom']},{o['statut']},{o['date']}" for o in OBJECTS]
        return "\n".join(lines), 200, {
            "Content-Type": "text/csv",
            "Content-Disposition": "attachment; filename=ad_objects.csv"
        }
    if fmt == "json":
        import json
        return app.response_class(
            json.dumps({"objects": OBJECTS, "total": len(OBJECTS)}, ensure_ascii=False, indent=2),
            mimetype="application/json",
            headers={"Content-Disposition": "attachment; filename=ad_objects.json"}
        )
    if fmt == "report":
        lines = ["=" * 60, "RAPPORT AD REPAIR PRO", "=" * 60]
        for o in OBJECTS:
            lines.append(f"[{o['type']:12}] {o['nom']:30} {o['statut']}")
        return "\n".join(lines), 200, {
            "Content-Type": "text/plain",
            "Content-Disposition": "attachment; filename=rapport_ad.txt"
        }
    return jsonify({"error": "Format inconnu"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
