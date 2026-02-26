<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=30&pause=1000&color=092E20&center=true&vCenter=true&width=600&lines=🏫+HarmonySchool2;School+Incident+Management;Built+with+Django+%26+DRF" alt="Typing SVG" />

<br/>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Django-6.0-092E20?style=for-the-badge&logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/DRF-3.16-ff1709?style=for-the-badge&logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql&logoColor=white" />
  <img src="https://img.shields.io/badge/JWT-Auth-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Bootstrap-UI-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white" />
  <img src="https://img.shields.io/badge/Chart.js-Charts-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white" />
  <img src="https://img.shields.io/badge/WhiteNoise-Static-lightgrey?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Private_Project-blueviolet?style=for-the-badge&logo=github&logoColor=white" />
</p>

<br/>

<blockquote>
🔒 <strong>This is a private project.</strong> This repository is shared for <em>showcase & concept preview</em> purposes only.
</blockquote>

<br/>

</div>

---

<div align="center">

## 🎯 What is HarmonySchool2?

</div>

**HarmonySchool2** is a full-stack web application designed to help schools **report, track and manage internal incidents** — from IT failures and infrastructure damage to security events and maintenance requests.

Built with a focus on **clean role-based access control**, the system ensures that every user — whether an administrator, teacher, staff member or student — sees exactly what they need and nothing more.

> It ships with a **server-rendered multi-role dashboard** and a **JWT-secured REST API** ready for any frontend or mobile integration.

<br/>

---

<div align="center">

## ✨ Core Features

</div>

<br/>

<table>
  <tr>
    <td valign="top" width="50%">

### 🔐 Role-Based Access Control
4 built-in roles — **Admin, Enseignant, Personnel, Etudiant** — each carrying a custom set of permissions pulled from a fully database-driven permission engine. No hardcoded strings.

### 📋 Incident Lifecycle
Full CRUD with status flow:
`Nouveau` → `En cours` → `Résolu` → `Fermé`
Priority levels: `Faible` `Moyenne` `Élevée` `Critique`

### 📎 File Attachments
Attach files directly to incident reports. All uploads stored under `media/pieces_jointes/`.

### 📊 Live Dashboard Charts
Role-scoped **Chart.js** visualisations — category and priority breakdowns refreshed on each load.

</td>
<td valign="top" width="50%">

### 🌐 REST API
Full CRUD for users, students, teachers and classes.
JWT **access + refresh** token flow via `simplejwt`.

### 👥 User & Role Management
Admin panel to create, edit and delete users with role assignment. Each role holds up to **12 configurable permissions**.

### 📍 Location Tracking
Tag incidents to a specific **building → floor → room**.

### 🎓 Extended Profiles
Students and teachers extend `Utilisateur` via **Django multi-table inheritance** — one login, two specialised profiles.

</td>
  </tr>
</table>

<br/>

---

<div align="center">

## 🛠️ Tech Stack

</div>

<br/>

<div align="center">

|  | Technology | Version | Role |
|:---:|:---|:---:|:---|
| 🐍 | **Python** | `3.13` | Runtime |
| 🎸 | **Django** | `6.0` | Web framework |
| ⚡ | **Django REST Framework** | `3.16` | REST API layer |
| 🔑 | **simplejwt** | `5.5` | JWT authentication |
| 🗄️ | **MySQL 8** via XAMPP | `—` | Primary database |
| 🔧 | **django-environ** | `0.12` | `.env` config loading |
| 🌍 | **django-cors-headers** | `4.9` | CORS policy |
| 🔍 | **django-filter** | `25.2` | API query filtering |
| 🖼️ | **Pillow** | `12.0` | File & image handling |
| ⚙️ | **WhiteNoise** | `6.11` | Static file serving |
| 🎨 | **Bootstrap** | `—` | Dashboard UI |
| 📈 | **Chart.js** | `—` | Dashboard charts |

</div>

<br/>

---

<div align="center">

## 🏗️ Architecture Overview

</div>

```
🏫 harmonySchool2/
│
├── ⚙️  harmonySchool2/          Django project — settings, root URLs, wsgi
│
├── 📦 dashboard/                Main application
│   ├── models.py                10 models (see below)
│   ├── views.py                 Role-scoped dashboards + full CRUD views
│   ├── decorators.py            @permission_required  @role_required
│   ├── forms.py                 Django forms for every entity
│   ├── migrations/              4 migration files incl. data migration
│   ├── management/commands/
│   │   └── seed_data.py         Idempotent seeder — roles, users, categories
│   ├── static/dashboard/        CSS · JS (charts) · images
│   └── templates/dashboard/     All HTML templates + templatetags
│
└── 📡 api/                      REST API
    ├── views.py                 DRF ViewSets
    ├── serializers.py           5 serializers with nested reads / write IDs
    └── urls.py                  DefaultRouter — users, students, teachers, classes
```

<br/>

---

<div align="center">

## 🗃️ Data Models

</div>

<br/>

```
┌─────────────────────────────────────────────────────────────────┐
│                        CORE MODELS                              │
├──────────────┬──────────────┬──────────────┬────────────────────┤
│  Permission  │     Role     │  Utilisateur │      Incident      │
│  ──────────  │  ──────────  │  ──────────  │  ────────────────  │
│  codename    │  nom         │  email ★     │  titre             │
│  label       │  permissions │  nom/prenom  │  statut / priorite │
│              │  (M2M) ──►   │  role (FK)   │  categorie (PROT.) │
│              │  Permission  │  actif       │  assigne (NULL)     │
│              │              │              │  lieu    (NULL)     │
└──────────────┴──────────────┴──────┬───────┴────────────────────┘
                                     │ MTI (multi-table inheritance)
                          ┌──────────┴──────────┐
                          │                     │
                     Etudiant              Enseignant
                     ────────              ──────────
                     classe (FK)           specialite
                     date_naissance        classes (M2M)
                     adresse
```

<br/>

> **★** `email` is the `USERNAME_FIELD` — used for login instead of a username.
> **PROT.** = `on_delete=PROTECT` — safe guard against accidental cascade deletes.

<br/>

---

<div align="center">

## 🔒 Role & Permission System

</div>

<br/>

<div align="center">

| Role | 🎚️ Access Level |
|:---:|:---|
| 👑 **Admin** | Full access — bypasses **all** permission checks automatically |
| 👨‍🏫 **Enseignant** | View & update incidents · Read-only categories & locations |
| 🧑‍💼 **Personnel** | Create & view incidents · Read-only categories & locations |
| 🎓 **Etudiant** | Create and view **own incidents only** |

</div>

<br/>

<details>
<summary><b>📋 All 12 permission codenames</b></summary>
<br/>

```
view_incident          view_categorie         view_utilisateur       view_role
view_own_incident      manage_categorie       manage_utilisateur     manage_role
create_incident        view_lieu
update_incident        manage_lieu
```

Each `Permission` row is linked to `Role` via a `ManyToManyField`.
Decorator logic: if `role.nom == "Admin"` → instant pass. Otherwise → `role.permissions.filter(codename=...).exists()`.

</details>

<br/>

---

<div align="center">

## 🌐 REST API

</div>

<br/>

**Base URL:** `http://localhost:8000/api/` &nbsp;|&nbsp; **Auth:** `Authorization: Bearer <token>`

```http
POST   /api/users/login/       →  🔑 Get access + refresh tokens
POST   /api/token/refresh/     →  ♻️  Renew access token (no re-login)

GET    /api/users/             →  👥 List users
GET    /api/students/          →  🎓 List students
GET    /api/teachers/          →  👨‍🏫 List teachers
GET    /api/classes/           →  🏫 List classes
```

<details>
<summary><b>📨 Sample login request & response</b></summary>

**Request**
```json
POST /api/users/login/
{
  "email": "admin@harmonyschool2.com",
  "password": "••••••••"
}
```

**Response**
```json
{
  "access":  "eyJhbGciOiJIUzI1NiIs...",
  "refresh": "eyJhbGciOiJIUzI1NiIs...",
  "user": {
    "id": 1,
    "nom": "Admin",
    "prenom": "System",
    "email": "admin@harmonyschool2.com",
    "role": { "id": 1, "nom": "Admin", "permissions": ["view_incident", "..."] }
  }
}
```

</details>

<br/>

---

<div align="center">

<br/>

**Made with ❤️ — Private project · All rights reserved**

<br/>

<img src="https://img.shields.io/badge/Django-6.0-092E20?style=flat-square&logo=django&logoColor=white" />
<img src="https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white" />

</div>
