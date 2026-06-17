# 🛡️ AD Repair Pro — Web Edition

## Lancer en local (30 secondes)

```bash
pip install flask gunicorn
python app.py
```
Ouvre : http://localhost:5000

---

## Docker (local ou serveur)

```bash
docker build -t ad-repair-pro .
docker run -p 5000:5000 ad-repair-pro
```
Ouvre : http://localhost:5000

---

## Déployer gratuitement sur Render.com (3 min)

1. Pousse ce dossier sur GitHub
2. Va sur https://render.com → **New Web Service**
3. Connecte ton repo GitHub
4. Render détecte `render.yaml` automatiquement
5. Clique **Deploy** → URL publique en 2 minutes

---

## Déployer sur Railway.app (2 min)

1. Va sur https://railway.app → **New Project**
2. **Deploy from GitHub repo** → sélectionne ton repo
3. Railway détecte le `Dockerfile` automatiquement
4. URL publique générée immédiatement

---

## Structure

```
ad_repair_web/
├── app.py              # Backend Flask + API REST
├── templates/
│   └── index.html      # Interface complète (HTML/CSS/JS)
├── requirements.txt    # flask + gunicorn
├── Dockerfile          # Container prêt
└── render.yaml         # Config Render.com
```

## API endpoints

| Route | Description |
|-------|-------------|
| `GET /` | Interface web |
| `GET /api/analyse` | Analyse d'intégrité + objets |
| `GET /api/repair` | Réparation |
| `GET /api/defrag` | Défragmentation |
| `GET /api/backup` | Sauvegarde |
| `GET /api/export/csv` | Export CSV (téléchargement) |
| `GET /api/export/json` | Export JSON (téléchargement) |
| `GET /api/export/report` | Rapport texte (téléchargement) |
