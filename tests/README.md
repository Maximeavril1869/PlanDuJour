# Tests

Vérifications automatiques de l'app : un navigateur (Chromium) est piloté par un script, ouvre `index.html` et contrôle le comportement. Ils ne servent pas à utiliser l'app, seulement à vérifier qu'une modification n'a rien cassé.

## Lancer

Depuis la racine du dépôt (Python 3 requis) :

```
pip install playwright
playwright install chromium
PYTHONDONTWRITEBYTECODE=1 python3 tests/test_calendrier.py
```

Le script affiche `OK` ou `ECHEC` pour chaque vérification et se termine par le nombre d'échecs. `PYTHONDONTWRITEBYTECODE=1` évite de modifier les fichiers `.pyc` que git suit dans `tests/__pycache__/`.

## Contenu

| Fichier | Vérifie |
|---|---|
| `test_travail_hors_presence.py` | Travail hors présence (0.47.0) : ajout avant, après et pendant une pause, pas de double compte, Perso et trajets exclus, week-end, chrono en cours ou oublié, bloc à heure fixe, barre « Travail du jour » |
| `test_demi_journee.py` | Demi-journée : cible de présence divisée par deux, liste « Durée de la journée », barre du jour, conservation au rechargement |
| `test_journee_personnalisee.py` | Journée personnalisée : cible saisie à la main, priorité sur la demi-journée, valeur invalide, conservation au rechargement, week-end sans cible |
| `test_chronos_simultanes.py` | Plusieurs tâches sans heure en même temps : barres « en cours », sous-activités, bloc à heure fixe, Pause |
| `test_ordre_jour.py` | Page du jour : « Présence du jour » juste sous le profil, puis « Départ et retour », puis « Présence au travail » ; carte « Tâches » (Jour et Récap) |
| `test_reinitialisation.py` | Réinitialisation : confirmation par mot, réglages vierges, effacement des jours et des copies, rechargement, ajout d'un bloc dans l'app vierge |
| `test_pliage.py` | Cartes repliables fermées au départ (Réglages, page du jour : Présence, Sans heure, Revue du jour), dépliage au tap et conservation de l'état |
| `test_regroupements.py` | Catégories en menus repliables fermés au départ : « Sans heure » (ordre, compteur, tri, état conservé) et Réglages (Activités, Tâches habituelles : ajout, suppression, ouverture sur erreur de saisie) |
| `test_arborescence.py` | Catégories en arbre : chemin dans les listes et « Sans heure », choix du parent, suppression qui remonte les enfants, profondeur 8, réparation des boucles et parents inexistants |
| `test_statuts.py` | Statuts Travail / Perso / Hors : lecture et héritage, trois menus et arbre imbriqué dans Réglages, changement de statut, rangement sous un autre parent, ajout et suppression, anciens réglages |
| `test_stats_arbre.py` | Stats en arbre : totaux par statut et par catégorie, activités et sous-activités, « Sans catégorie » en Hors, catégorie supprimée, période sans temps, absence de double compte, pliage conservé |
| `test_sauvegarde.py` | Rappel de sauvegarde : bandeau présent sur les quatre onglets, quand il apparaît (délai, report, état illisible), « Exporter maintenant » (téléchargement, feuille de partage acceptée ou annulée), ce qui compte comme une modification, réglage du délai, import et réinitialisation |
| `test_passages.py` | Passages d'une tâche sans heure : chrono répété, créneaux et Stats, panneau (saisie, suppression, effacement), ancien temps réel converti, bloc ponctuel, sous-activités inchangées |
| `test_maintenant.py` | Ligne « maintenant » (horloge simulée) : position proportionnelle, avance seule, absente hors plage et sur un autre jour, défilement à l'ouverture sans reprise de la page, ligne dans le Récap |
| `test_export_jour.py` | Export Calendrier du jour même (heure simulée) : choix de période, heures réelles / en cours / à venir, 7 jours dès aujourd'hui ou dès demain, un événement par passage, identifiants stables, rien de coché |
| `test_raccourcis.py` | Envoi vers Raccourcis (presse-papiers et lien simulés, heure simulée) : lien et JSON, id entre crochets (unicité, non-inclusion, stabilité après changement de titre et d'heure), périodes, un événement par passage, envoi vide sans ouverture du raccourci, repli par le texte, bouton .ics conservé |
| `test_temps_restant.py` | Temps restant avant le prochain événement sur la ligne « maintenant » (0.44.0, heure simulée : prochain bloc plutôt que le coucher, diminue avec l'heure, coucher quand plus aucun bloc, rien si plus rien ce jour-là) ; Récap rattrapé à l'ouverture de l'onglet et au retour dans l'app (`visibilitychange`) |
| `test_noms_passages.py` | Nom d'un passage : champ « Dossier » au ▶, nom dans la barre « en cours » et la frise, espaces réduits et 60 caractères, correction dans le panneau, relu au chargement, Stats par nom sous la tâche (« Sans détail »), titre Calendrier « Tâche · Nom », ids Raccourcis inchangés |
| `test_coupure_presence.py` | Pause et départ du travail (0.37.0, horloge simulée) : boutons Pause et « Je pars » coupent les passages et sous-activités des blocs sans heure, bloc à heure fixe intact, reprise sans relance, action démarrée à la même minute, saisie à la main (coupe à l'heure saisie, action démarrée après laissée), temps déjà terminé inchangé |
| `test_bandeau_hors_ligne.py` | Bannière « Hors ligne » (0.36.0, faux serveur Supabase) : absente en ligne, apparition immédiate réseau coupé, juste au-dessus des onglets, aucun toucher intercepté, visible sur les quatre onglets, barre d'enregistrement de Réglages au-dessus, modification possible hors ligne puis envoyée au retour, Wi-Fi sans internet (serveur muet), absente sans compte, retirée à la déconnexion |
| `test_sync.py` | Synchronisation (0.35.0, faux serveur Supabase en mémoire, deux appareils simulés) : carte sans compte et aucun appel réseau, mauvais mot de passe, connexion et premier envoi, mot de passe jamais stocké, second appareil qui reçoit, relève automatique, suppression propagée, première synchro (le serveur l'emporte, copie gardée), conflit ordinaire, hors ligne puis retour, jeton expiré renouvelé, session perdue, déconnexion, réglages en cours de saisie protégés |
| `test_recherche.py` | Recherche d'une tâche (0.40.0) : groupes Prévu / Fait ou passé, heures, ordre, raté, messages vides. |
| `test_bas_ecran.py` | « À confirmer » et bloc en cours dans le bas fixé (0.39.0) : au-dessus des onglets, ordre, défilement, Fait, jour passé laissé dans la page, autre onglet. |
| `test_bandeau_encours.py` | Bandeau « en cours » (0.38.0) : fixé au-dessus des onglets, reste en bas au défilement, absent un autre jour ou un autre onglet, disparaît à l'arrêt. |
| `test_choix_date.py` | Choisir un jour dans le calendrier (0.34.0) : champ date sur le libellé, saut lointain, flèches et « Aujourd'hui » après, champ vidé, absent du Récap. |
| `test_retrait_jour.py` | Retirer une activité récurrente pour un jour (0.33.0) : bouton, ligne « Rétablir », un seul jour touché, frise / Récap / export Calendrier, refus avec heures réelles, nettoyage des données. |
| `test_reperes.py` | Départ et retour de chez soi (0.32.0) : carte fermée au départ, boutons à l'heure du moment, lignes de la frise et du Récap (six lignes triées, présence ouverte sans ligne de départ, pause ouverte sans fin), correction à la main (heure invalide, retour avant départ, champ vidé), jour passé, `cleanTrip`, plage de la frise et libellés qui ne se chevauchent pas, rien en semaine type ; écarts entre blocs et repères (0.32.1) : lever → départ → train, repère dans un bloc, pause terminée grisée et pause en cours non grisée, affichage frise et Récap |
| `test_stockage.py` | Demande de stockage persistant : accordée, déjà accordée, refusée, en erreur, interface absente (système simulé) ; affichage dans Réglages |
| `test_cochables.py` | Sous-activités cochables : cases à la main, coche d'office à l'arrêt du chrono et à la saisie d'un temps, panneau du bloc, jour passé, lecture de données invalides |
| `test_calendrier.py` | Démarrage sans erreur, export vers Calendrier par case à cocher (`toCal`, codes, rappel facultatif, `.ics`), premier lancement vierge (aucune activité, rien d'enregistré, bandeau, réglages illisibles), case conservée après rechargement ; fournit aussi `seed_defaults` (anciennes valeurs d'origine en fixture) |

## Règles

- Aucune donnée réelle : libellés inventés (`Réunion test`, `Rdv app`).
- Depuis la 0.31.1 l'app démarre **vierge** : un test qui a besoin des anciens profils ou activités les enregistre avec `seed_defaults(pg)` (`tests/test_calendrier.py`).
- Les tests lisent le stockage du navigateur (`localStorage`) ; chaque test démarre avec un navigateur vierge.
- Les anciens fichiers `test_lot*.js` cités dans `STATUS.md` et `CONVENTIONS.md` ne sont pas dans le dépôt ; ces tests-ci les remplacent progressivement, un domaine à la fois.

