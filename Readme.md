# Retry HTTPX Client

Ce projet démontre la création d’un client HTTP asynchrone en Python, basé sur `httpx.AsyncClient`, avec une stratégie de **retry automatique** en cas de `httpcore.ConnectError`.

## 🚀 Fonctionnalités

- Gestion des erreurs de connexion (`ConnectError`)
- Retry configurable (par défaut : 2 tentatives supplémentaires)
- Attente progressive (`asyncio.sleep`) entre les tentatives
- Tests unitaires avec simulation d’erreurs via `pytest-mock`

## 🔧 Installation

Créez un environnement virtuel, puis installez les dépendances :

```bash
python -m venv venv
source venv/bin/activate  # sous Windows : venv\Scripts\activate
pip install -r requirements.txt
