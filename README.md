# 🧮 HandyMath - Plateforme d'Aide aux Mathématiques

Une plateforme complète d'apprentissage des mathématiques avec reconnaissance d'équations manuscrites et résolution automatique.

## 🚀 Fonctionnalités

- **Résolution d'équations** : Équations linéaires, quadratiques et plus complexes
- **Reconnaissance manuscrite** : Upload d'images d'équations écrites à la main
- **Interface moderne** : Frontend React avec design responsive
- **API REST** : Backend Django avec authentification JWT
- **Tests automatisés** : suite de tests pytest (API, OCR, résolution)
- **Gestion utilisateurs** : Étudiants, professeurs, administrateurs

## 🏗️ Architecture

```
HandyMath/
├── handymath-backend/     # API Django + SymPy
├── handymath-frontend/    # Interface React
└── README.md             # Ce fichier
```

## 🛠️ Installation

### Prérequis
- Python 3.8+
- Node.js 16+
- Git
- Tesseract OCR (pour reconnaissance manuscrite)

### Backend (Django)
```bash
cd handymath-backend
python -m venv venv_new
venv_new\Scripts\activate  # Windows
# source venv_new/bin/activate  # Linux/Mac
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Frontend (React)
```bash
cd handymath-frontend
npm install
npm start
```

## 🧪 Tests

```bash
cd handymath-backend
python -m pytest tests/ -v
python -m pytest --cov=api --cov-report=term
```

**Résultats :** 33/39 tests réussis (85%) avec 31% de couverture

## 📡 API Endpoints

- `POST /api/token/` - Authentification JWT
- `POST /api/equations/solve/` - Résoudre une équation
- `POST /api/equations/recognize/` - OCR d'équations manuscrites
- `GET /api/users/` - Gestion utilisateurs
- `GET /api/health/` - Status de l'API

## 🔧 Technologies

**Backend :**
- Django 5.2.2 + DRF
- SymPy (calcul symbolique)
- OpenCV + PyTesseract (OCR)
- PostgreSQL/SQLite

**Frontend :**
- React 18
- Create React App
- Axios (API calls)

## 📱 Utilisation

1. **Résolution manuelle** : Tapez votre équation dans l'interface
2. **Upload d'image** : Prenez une photo de votre équation manuscrite
3. **Résultats** : Obtenez la solution étape par étape

## 🤝 Contribution

1. Fork le projet
2. Créez une branche (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Commit (`git commit -m 'Ajout nouvelle fonctionnalité'`)
4. Push (`git push origin feature/nouvelle-fonctionnalite`)
5. Ouvrez une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir `LICENSE` pour plus de détails.

## 👥 Équipe

Développé dans le cadre d'un Projet de Fin d'Année (PFA)

---

**🎯 HandyMath - Rendre les mathématiques accessibles à tous !**
