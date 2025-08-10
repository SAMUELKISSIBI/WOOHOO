# WOOHOO — OSINT Email Enumeration (holehe-like)

Commande simple :

```bash
woohoo email@example.com
```

## Installer

```bash
python -m venv .venv && source .venv/bin/activate
pip install -U pip
pip install -e .
```

## Sortie et couleurs
- **VERT (YES)** : forte probabilité que l'email existe pour le service.
- **JAUNE (MAYBE)** : réponse ambigüe (à vérifier manuellement).
- **ROUGE (NO)** : probablement pas de compte.

Chargement avec spinner et compteur, puis liste colorée des sites.


Définissez votre adresse via la variable d'environnement :

```bash
# Windows PowerShell
```


## Providers inclus

- `gravatar` (réel)
- `example_site` (gabarit)

Ajoutez vos providers dans `woohoo/providers/` et listez-les dans `PROVIDERS`.