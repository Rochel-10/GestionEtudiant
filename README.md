# 🎓 Gestion Étudiant

Application desktop **Python / Tkinter** de gestion CRUD des étudiants avec base de données MySQL via XAMPP.

---

## 📋 Fonctionnalités

- 🔐 Authentification (Login / Logout)
- ➕ Ajouter un étudiant
- ✏️ Modifier les informations d'un étudiant
- 🗑️ Supprimer un étudiant
- 📋 Afficher la liste des étudiants

---

## 🖼️ Aperçu de l'application

---
### 🔐 Interface de connexion
> *Page de login pour accéder à l'application*

![Login](photo/login.png)

---
### ➕ Ajouter un étudiant
> *Formulaire de saisie pour enregistrer un nouvel étudiant*

![Ajouter](photo/Ajouter.png)

---
### ✏️ Modifier un étudiant
> *Modification des informations d'un étudiant existant*

![Modifier](photo/Modifier.png)

---
### 🗑️ Supprimer un étudiant
> *Confirmation avant suppression définitive d'un étudiant*

![Supprimer](photo/Supprimer.png)

---
### 💻 Extrait du code source
> *Aperçu d'une partie du code Python / Tkinter de l'application*

![Code](photo/code.png)

---

## 🗄️ Configuration de la base de données (XAMPP)

> Ce projet utilise **MySQL** via XAMPP. Assure-toi que **Apache** et **MySQL** sont bien démarrés.

### ▶️ Démarrage de XAMPP
> *Les services Apache et MySQL doivent être en vert (Started)*

![XAMPP](photo/XAMPP.png)

### 🗃️ Base de données `note_eleve` dans phpMyAdmin
> *Structure de la base de données utilisée par l'application*

![Base de données](photo/bd_note_eleve.png)

---

## 🛠️ Technologies utilisées

| Technologie | Rôle |
|-------------|------|
| Python | Langage principal |
| Tkinter | Interface graphique (GUI) |
| MySQL | Base de données |
| XAMPP | Serveur local (Apache + MySQL) |
| mysql-connector-python | Connexion Python ↔ MySQL |

---

## ⚙️ Installation & Lancement

### 1. Cloner le projet
```bash
git clone https://github.com/Rochel-10/GestionEtudiant.git
cd GestionEtudiant
```

### 2. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 3. Démarrer XAMPP
- Lance **XAMPP Control Panel**
- Démarre **Apache** et **MySQL**
- Crée la base de données `note_eleve` dans phpMyAdmin

### 4. Configurer la connexion MySQL dans le code
```python
connexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="note_eleve"
)
```

### 5. Lancer l'application
```bash
python main.py
```

---

## 📁 Structure du projet

---

## 👤 Auteur

**Rochel** — [@Rochel-10](https://github.com/Rochel-10)