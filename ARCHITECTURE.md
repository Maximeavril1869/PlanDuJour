# ARCHITECTURE — Plan du jour

Vue d'ensemble du fonctionnement de l'app. Les **règles de travail** sont dans [CONVENTIONS.md](CONVENTIONS.md), l'**avancement par lot** dans [STATUS.md](STATUS.md), l'**historique des opérations** dans [CARNET.md](CARNET.md).

Version décrite : **0.49.1**.

## 1. Principe

Une PWA (application web installable) pour iPhone et iPad. **Un seul fichier de code** (`index.html` : HTML + CSS + JavaScript), aucun framework, aucune dépendance. **Local d'abord** : toutes les données sont dans le `localStorage` de l'appareil et l'app marche hors ligne (le service worker la met en cache). Depuis la 0.35.0, une copie est **synchronisée avec un compte Supabase** quand l'utilisateur est connecté (§7, CONVENTIONS §54) ; sans connexion, rien ne quitte l'appareil.

```mermaid
flowchart LR
  U[Utilisateur<br/>iPhone / iPad] --> APP[index.html<br/>HTML + CSS + JS]
  APP <--> LS[(localStorage<br/>réglages + jours)]
  SW[sw.js<br/>cache hors ligne] -. sert les fichiers .-> APP
  APP -->|.ics, .json| SH[Feuille de partage iOS]
  SH --> CAL[Calendrier / Fichiers]
  APP -->|JSON via presse-papiers + lien shortcuts://| RAC[Raccourci iOS «Plan du jour»]
  RAC -->|crée ou met à jour, id dans les Notes| CAL
  GH[GitHub Pages<br/>branche main] -->|déploie| SW
  APP <-->|fetch toutes les 5 s si connecté| SB[(Supabase<br/>table donnees)]
```

## 2. Fichiers

| Fichier | Rôle |
|---|---|
| `index.html` | Toute l'app (≈ 3690 lignes) |
| `sw.js` | Service worker : cache `plandujour-<version>`, hors ligne |
| `manifest.json` | Manifeste PWA (nom, icônes, plein écran) |
| `icon-180.png`, `icon-192.png`, `icon-512.png` | Icônes |
| `CONVENTIONS.md` | Règles et décisions de conception, par lot |
| `STATUS.md` | État par lot, « fini veut dire », points à valider |
| `CARNET.md` | Journal daté de toutes les opérations |
| `ARCHITECTURE.md` | Ce fichier |

`APP_VERSION` (dans `index.html`) et `VERSION` (dans `sw.js`) doivent avoir la même valeur (CONVENTIONS §10).

## 3. Structure du script (`index.html`)

Sections dans un ordre fixe, repérées par `// ==== N. NOM ====`.

| Section | Contenu |
|---|---|
| 1. CONFIG | Clés de stockage, versions de données, constantes |
| 2. TEMPS | Lecture et affichage des heures (minutes depuis minuit, `HH:MM` 24 h), dates |
| 3. VALEURS PAR DÉFAUT | Réglages de départ, activités, profils, catégories, `emptyDay` |
| 4. STOCKAGE | Lecture, migration et nettoyage (`sanitize`, `sanitizeDays`), écriture |
| 5. VALIDATION | Contrôle des saisies |
| 5B. PLANNING | Cœur métier pur : `resolveProfile`, `buildDay`, `timeEntries`, `statsFor`, `workReport` |
| 6. VUE | Rendu des quatre onglets et des éditeurs |
| 7. ÉVÉNEMENTS | Actions : chrono, calendrier, export / import, revue du jour, panneau d'un bloc |
| 7B. SYNCHRONISATION | Connexion, jetons, envoi et lecture des changements, conflits, carte Réglages › Synchronisation (0.35.0) |
| 8. INIT | Démarrage, enregistrement du service worker |

`window.PDJ` expose quelques fonctions pures (`buildDay`, `statsFor`, `workReport`, `calendarEvents`…) pour les tests automatisés.

## 4. Écrans

Quatre onglets : **Jour**, **Récapitulatif**, **Stats**, **Réglages**.

| Onglet | Rôle | Fonctions principales |
|---|---|---|
| Jour | Plan de la journée en frise (avec ligne « maintenant », qui porte le temps restant avant le prochain événement, calculé par `nextEvent` : début de bloc, repère ou coucher, 0.44.0 ; et lignes de repère : départ et retour de chez soi, arrivée, pauses et départ du travail), chrono, présence, départ et retour, sous-tâches, revue du jour, « Tâches » (ex-« Sans heure ») regroupées par catégorie | `renderDay` |
| Récapitulatif | Recherche d’une tâche, puis semaine réelle (vrais profils, congés, reports) ou semaine type | `renderRecap` |
| Stats | Jour / semaine / mois : temps de travail (présence + travail hors présence) face à la cible du jour, arbre Travail / Perso / Hors › catégories › activités avec un total à chaque niveau (0.24.0), puis par activité | `renderStats`, `statsTree` |
| Réglages | Profils, congés, activités, catégories, tâches habituelles, sauvegarde, export calendrier | éditeurs de la section 6 |

**Pliage.** Trois niveaux de menus repliables, tous fermés au départ, état conservé en mémoire seulement : les cartes (`details.card.fold`, état dans `foldClosed` pour Réglages), les lignes d'un éditeur (`details.rowfold`, `openRows`) et, depuis la 0.21.0, les groupes de catégorie (`details.grp`) dans « Sans heure » (`sansCatOpen`), « Activités » et « Tâches habituelles » (`openRows`). Voir CONVENTIONS §32 et §35. **Arbre des catégories** (0.23.0) : chaque catégorie porte un `parent` optionnel (un seul), profondeur ≤ 8, chemin « A › B » calculé par `catPath` ; voir CONVENTIONS §37. **Statuts** (0.23.1) : Travail / Perso / Hors portés par la racine et hérités par les descendantes (`catKind`) ; dans Réglages, trois menus de statut contenant un menu par catégorie, imbriqués (§38). **Stats en arbre** (0.24.0) : `statsTree` renvoie trois statuts, leurs catégories imbriquées et un total à chaque niveau (§39).

## 5. Données

Deux objets JSON versionnés, plus des copies de sécurité.

| Clé `localStorage` | Contenu | Version |
|---|---|---|
| `plandujour.reglages` | Réglages : activités, profils, congés, catégories, modèles de tâches, cible de travail | `DATA_VERSION = 3` |
| `plandujour.jours` | Données par date (`YYYY-MM-DD`) ; `half` = demi-journée (0.45.0, cible de présence ÷ 2 dans `workReport`) ; `target` = cible de présence personnalisée en minutes (0.46.0, prioritaire sur `half`) | `DAYS_VERSION = 2` |
| `plandujour.jours.sauvegarde` | Copie brute si les jours sont illisibles | — |
| `plandujour.sauvegarde` | Rappel de sauvegarde, propre à l'appareil : dernier export, première modification non sauvegardée, report, délai (0.25.0, §40) ; jamais exporté | — |
| `plandujour.avant-import.reglages` / `.jours` | État précédent, gardé avant un import (une génération) | — |
| `plandujour.sync.session` | Jetons de connexion (jamais le mot de passe) ; propre à l'appareil, jamais exporté | — |
| `plandujour.sync.meta` | Curseur de lecture, empreinte de chaque clé à la dernière synchro, première lecture faite ; propre à l'appareil | — |
| `plandujour.sync.conflits` | Copies de ce qui a été écrasé lors d'un conflit (5 dernières) | — |

```mermaid
erDiagram
  REGLAGES ||--o{ ACTIVITE : "activities"
  REGLAGES ||--o{ PROFIL : "profiles"
  REGLAGES ||--o| CONGES : "leave"
  REGLAGES ||--o{ CATEGORIE : "categories"
  REGLAGES ||--o{ MODELE : "templates"
  ACTIVITE ||--o{ SOUS_ACTIVITE : "children"
  JOUR ||--o{ PONCTUEL : "ponctuels"
  JOUR ||--o{ TEMPS_REEL : "real (par clé de bloc)"
  JOUR ||--o{ SEGMENT : "segs (sous-activités)"
  JOUR ||--o{ SOUS_TACHE : "subtasks"
  JOUR ||--o{ TRACE_REVUE : "review"
  JOUR ||--o| PRESENCE : "presence"
```

**Premier lancement** (0.31.1) : rien d'enregistré, stockage illisible ou indisponible → `blankSettings()` (app vierge, voir CONVENTIONS §49). `defaultSettings()` ne sert plus qu'à lire d'anciennes données et de fixture aux tests.

Un jour (`emptyDay`) : `{ real, ponctuels, subtasks, review, profile, segs, presence, kidsDone, trip, removed }`. `removed` = ids d'activités récurrentes retirées ce jour-là (0.33.0, CONVENTIONS §52) ; `buildDay` les ignore. `trip = { leave, home }` : départ de chez soi et retour chez soi, minutes ou `null` (0.32.0, CONVENTIONS §50) ; avec la présence (arrivée, pauses, départ) il alimente `dayMarks`, les lignes de repère de la frise et du Récap. `buildDay` balaie blocs et repères ensemble pour calculer les écarts (`gaps`, avec `pause` pour une pause terminée) : voir CONVENTIONS §51. `kidsDone[clé du bloc][idSousActivité] = true` : sous-activités cochées « faites » ce jour-là (0.22.0, voir CONVENTIONS §36). Dans `segs`, une entrée de `cid` vide est un **passage** d'une tâche sans heure sans sous-activité (0.25.3, CONVENTIONS §42) ; elle peut porter un `name` facultatif (0.30.0, CONVENTIONS §47), conservé par `cleanSegs` pour les passages seulement.

Clé d'un bloc : `act:<id>` pour une activité de Réglages, `p:<id>` pour un bloc ponctuel du jour.

Changer un format impose d'incrémenter la version **et** d'écrire la migration (CONVENTIONS §7). Les champs additifs facultatifs, lus avec une valeur par défaut, n'en demandent pas.

## 6. Calcul d'une journée

```mermaid
flowchart TD
  R[Réglages] --> RP[resolveProfile<br/>choix manuel, congé, jour de semaine]
  J[Données du jour] --> RP
  RP --> BD[buildDay<br/>fonction pure]
  R --> BD
  J --> BD
  BD --> P[placed : blocs placés et glissement]
  BD --> SP[spans : créneaux]
  BD --> AV[temps disponibles et alertes]
  BD --> RV[review : à reporter]
  P --> V[renderDay / renderRecap]
  SP --> V
  AV --> V
  RV --> V
  J --> TE[timeEntries]
  R --> TE
  TE --> ST[statsFor : par activité et catégorie]
  TE --> WR[workReport : présence + Travail hors présence vs cible]
  J --> WR
  ST --> VS[renderStats]
  WR --> VS
```

- **Profil du jour** : choix manuel pour le jour, sinon congé (si la date est dans une période), sinon le profil dont les jours contiennent le jour de la semaine, sinon le premier.
- **Comportement d'un bloc** : `fixed` (heure fixe), `flex` (glisse si ce qui précède déborde), `free` (sans heure, lancé au chrono ; sans sous-activité, refaisable plusieurs fois par jour en « passages »).
- **Chrono** : un seul chrono d'activité à la fois, sauf les tâches sans heure et leurs sous-activités, qui se cumulent (`closeForFreeStart`, 0.48.0) ; la présence au travail est un chrono à part, en parallèle.
- **Temps de travail** (0.47.0) : union de la présence nette des pauses et des activités de statut « Travail » faites en dehors (trajets exclus, `isTrip`), comparée à la cible du jour (7 h 42, demi-journée ou personnalisée), du lundi au vendredi hors congés ; le week-end et en congé la cible est 0.
- **Bas de l'écran** (0.38.0, 0.39.0) : « À confirmer » et blocs en cours fixés au-dessus des onglets. **Chronos** (0.42.0) : plusieurs tâches sans heure peuvent tourner ensemble. **Recherche** (0.40.0, 0.41.0) : dans le Récap, prévu et fait séparés.

## 7. Échanges avec l'extérieur

| Flux | Sens | Format | Détail |
|---|---|---|---|
| Export / import de sauvegarde | app ↔ Fichiers | JSON (`app: 'plandujour'`, `format: 1`) | Import validé par `sanitize` ; modes « tout remplacer » ou « réglages seulement » ; un bandeau en tête de tous les onglets rappelle d'exporter après N jours de modifications non sauvegardées (0.25.0) |
| Export vers Calendrier | app → Calendrier | `.ics` (UID `pdj-p-<id>` ou `pdj-<date>-<clé>`, code dans les Notes) | Jours suivants seulement ; **uniquement les blocs dont la case « Exporter vers Calendrier » (`toCal`) est cochée** ; rappel `VALARM` facultatif ; à ajouter dans un calendrier dédié « Plan du jour » |
| Envoi vers Raccourcis (0.28.0, id en 0.29.0) | app → Raccourcis → Calendrier | JSON `{from, to, events:[{id, title, start, end}]}` dans le presse-papiers, puis lien `shortcuts://run-shortcut?name=Plan%20du%20jour&input=clipboard` | `id` = code de l'export `.ics` entre crochets ; le raccourci cherche « Notes contient id » dans l'agenda « Travail », met à jour (titre, heures) ou crée ; ne supprime rien ; confirmation système à chaque lancement du lien |

L'app est la source unique : **il n'y a plus d'import depuis le calendrier** (retiré en 0.20.0). Un bloc n'est exporté que si la case est cochée, par défaut décochée.

```mermaid
flowchart LR
  A[Bloc de l'app<br/>case Exporter cochée] -->|export .ics<br/>code PDJ dans les Notes| C[(Calendrier<br/>« Plan du jour »)]
  B[Bloc non coché] -. reste dans l'app .-> B
  A -->|envoi vers Raccourcis<br/>id entre crochets dans les Notes| C
```

Au démarrage, l'app demande au système la protection du stockage (`navigator.storage.persist`, §41) et affiche le résultat dans Réglages › Sauvegarde.

### Synchronisation (0.35.0)

| Élément | Détail |
|---|---|
| Service | Supabase, projet `plan-du-jour` ; table `donnees (user_id, app, cle, valeur jsonb, maj)`, règles d'accès (RLS) : chacun ne voit que ses lignes ; inscriptions fermées |
| Clés | `reglages`, `jour:AAAA-MM-JJ` et `sauvegarde` (état du rappel de sauvegarde, partagé entre appareils) ; `valeur = { d: … }` (`d = null` : supprimé) |
| Envoi | 1,5 s après un enregistrement local (`syncTouch` dans `saveSettings` / `saveDays`) |
| Lecture | toutes les 5 s si l'app est visible, au retour dans l'app et au retour du réseau ; curseur `since` avec 3 s de marge |
| Conflit | version locale envoyée, version écrasée gardée ; première synchro d'un appareil : le serveur l'emporte |

```mermaid
flowchart LR
  A[Appareil A<br/>localStorage] -->|envoi des clés modifiées| T[(table donnees)]
  T -->|lecture toutes les 5 s| B[Appareil B<br/>localStorage]
  B -->|envoi| T
  T -->|lecture| A
```

**Coupure par la présence (0.37.0)** : `closeFreeRunning` (section Chrono de `index.html`) arrête les actions « sans heure » en cours quand la présence passe en pause ou en départ (boutons ou saisie), voir CONVENTIONS §56.

**Bannière « Hors ligne » (0.36.0)** : barre fine `#offbar` au-dessus des onglets, visible partout, qui ne bloque aucun toucher. Affichée si un compte est connecté et que le navigateur est hors ligne ou que la dernière synchro a échoué sur le réseau (`syncState.status === 'offline'`) ; mise à jour par `offbarUpdate()` (voir CONVENTIONS §55).

Hors synchronisation, GitHub ne reçoit que le code. Le dépôt ne contient aucune donnée saisie ; la clé publique Supabase y figure (sans danger : voir CONVENTIONS §54).

## 8. Déploiement

GitHub Pages, branche `main`, racine du dépôt, chemins relatifs. Le service worker n'est pas enregistré sur `localhost` (sauf `?sw=1`) pour ne pas servir de vieux fichiers en développement. Un changement de version vide l'ancien cache.

## 9. Tests

Dossier `tests/` : vérifications en navigateur automatisé (Chromium piloté par Python et Playwright), voir `tests/README.md`. Les anciens `test_lot*.js` cités dans `STATUS.md` et `CONVENTIONS.md` ne sont pas dans le dépôt (perdus avec les sessions précédentes) ; les nouveaux tests les remplacent un domaine à la fois.

## Identité visuelle (0.43.0, 2026-11-29)

Palette « Forêt sombre » (mode sombre uniquement, iPhone et iPad Pro toujours en sombre).

| Rôle | Valeur |
|---|---|
| Fond | #0E1612 |
| Surfaces | #17231C / #1F2F26 |
| Bordures | #26382E |
| Texte | #E3F0E8 |
| Texte secondaire | #7F9C8D |
| Accent | #5FBF8F |

Emplacement : bloc `:root` de `index.html` (variables `--bg`, `--card`, `--ink`, `--accent`…).
Polices : Avenir Next (texte), Arial Rounded MT Bold (titres) (système iOS, rien n'est chargé depuis le réseau).

## Tactile

Pas de zoom au double appui : style et garde dans le `<head>` de chaque page.

## Envoi au calendrier au départ (0.49.0)
`presenceAction('pres-out')` appelle `doShortcutSend('week0')` dans le même toucher (copie dans le presse-papiers puis lien `shortcuts://`).

## Mise en page (0.49.1)
`body` en colonne pleine hauteur, sans défilement : `#scroller` (en-tête et `main`) défile, `.tabbar` est dans le flux en bas. Ne pas revenir à un défilement de la page (`window.scrollTo`).
