# STATUS — Plan du jour

Version actuelle : **0.49.1**. Règles de travail : voir `CONVENTIONS.md`. Journal daté : voir `CARNET.md`. Le tableau ci-dessous s'arrête au lot 4 ; les lots 5 à 9 et les correctifs suivants sont décrits plus bas, version par version.

## Lots

| # | Lot | Statut | « Fini » veut dire |
|---|---|---|---|
| 1 | Saisie et stockage des contraintes | **Livré, à tester sur iPhone** | Voir ci-dessous |
| 2 | Plan du jour et recalage autour des rendez-vous | **Livré, à tester sur iPhone** | J'ajoute un rendez-vous à 9h et le bloc « 1h30 de concentration » se décale seul ; la journée s'affiche en timeline ; je saisis l'heure réelle d'arrivée et de départ du jour |
| 3 | Sous-tâches, détente et blocs à confirmer | **Livré, à tester sur iPhone** | Je coche des sous-tâches et je les retrouve après fermeture de l'app ; la détente s'affiche en permanence ; les blocs « à confirmer » se confirment en un tap ; quand ça déborde, l'app le dit sans rien supprimer |
| 3 bis | Reporter ce qui n'a pas été fait | **Livré, à tester sur iPhone** | Dans le train, j'ouvre « Revue du jour » et je reporte au lendemain (ou à un autre jour) ce que je n'ai pas fait, avec ses sous-tâches non cochées ; je peux annuler |
| 3 ter | Profils de journée (semaine, week-end, télétravail) | **Livré, à tester sur iPhone** | Le week-end a son lever et son coucher ; un jour de télétravail se choisit sur la page du jour, sans trajets |
| 4 | Export, import, statistiques et finitions iPhone / iPad | **Livré, à tester sur iPhone et iPad** | Je sauvegarde et restaure mes données par fichier ; je vois le temps réel par activité, par semaine et par mois ; l'app est confortable sur iPhone et iPad |

### Lot 4 bis (heures libres et congé) est fini quand, sur ton iPhone

1. Dans **Réglages**, le lever et le coucher d'un profil peuvent être **vides = libres**. Lever libre : rien n'est compté avant le premier bloc. Coucher libre : plus de temps disponible avant le coucher, plus d'encart Détente, plus d'alerte « après le coucher ».
2. Profils de départ : **Semaine** (lun.–jeu., 05:45–22:00), **Vendredi** (05:45, coucher libre), **Samedi** (libres), **Dimanche** (lever libre, coucher 22:00), **Télétravail** (choisi à la main, 06:45–22:00, sans trajets), **Congé** (libres, sans trajets).
3. Un profil peut avoir une **période** (« Du … Au … ») : il s'applique alors tout seul chaque jour de la période et passe avant les jours de la semaine. Deux heures facultatives l'accompagnent : **lever du dernier jour de travail avant** la période (dernier lundi–vendredi avant le début) et **coucher la veille de la reprise** (veille du premier lundi–vendredi après la fin ; le dimanche si le congé finit un vendredi). Un choix manuel du profil sur la page du jour passe avant ces ajustements.
4. Sur la page du jour, le sélecteur ne liste plus deux fois le profil habituel ; une note indique quand le lever ou le coucher a été ajusté pour un congé.
5. Les trajets sont retirés pendant un congé ; les autres activités restent (à retirer dans le profil si tu pars).

Vérifié côté code (navigateur automatisé) : tous les points, les calendriers de congé (début un lundi, fin un vendredi ou un dimanche), les anciens réglages à profils sans période, et les tests des lots précédents.

### Lot 4 est fini quand, sur ton iPhone et ton iPad

1. **Réglages → Sauvegarde → Exporter mes données** produit un fichier `plandujour-AAAA-MM-JJ.json` (réglages, profils, activités et tous les jours). Sur iPhone et iPad, la feuille de partage s'ouvre : « Enregistrer dans Fichiers » (iCloud Drive). L'export est refusé tant que des modifications de Réglages ne sont pas enregistrées.
2. **Importer un fichier…** lit le fichier, affiche un résumé (activités, profils, jours) et propose : **Tout remplacer sur cet appareil**, **Remplacer les réglages seulement (garder mes jours)** ou **Annuler**. Un fichier qui n'est pas un export de l'app est refusé sans rien modifier. Une copie de sécurité de l'état précédent est gardée dans l'appareil.
3. Usage prévu : tu configures sur l'iPhone, tu exportes, tu importes sur l'iPad avec « Réglages seulement » pour ne pas écraser le suivi de l'iPad.
4. L'onglet **Stats** affiche, pour une semaine (lun.–dim.) ou un mois, le temps réel passé par activité (fin réelle − début réel), avec des barres et le total. Flèches pour changer de période, « Aujourd'hui » pour revenir. Les blocs ratés, ou démarrés et pas arrêtés, ne comptent pas. Regroupement par nom d'activité.
5. Mise en page vérifiée sur un écran d'iPad (820 px) : aucun défilement horizontal sur les quatre onglets.

Vérifié côté code (navigateur automatisé, écrans iPhone et iPad) : tous les points, et les tests des lots 1 à 3 ter. Le partage vers Fichiers et le clavier se jugent sur l'appareil.

### Lot 3 ter (profils de journée) est fini quand, sur ton iPhone

1. Dans **Réglages**, la carte « Profils de journée » liste des profils : nom, lever, coucher, jours habituels, activités retirées. Le « + » en ajoute un. Valeurs de départ : Semaine (lun.–ven., 05:45–22:00), Week-end (sam.–dim., 07:30–22:30), Télétravail (sans jour, 06:45–22:00, retire les deux trajets). Les heures du week-end et du télétravail sont inventées : à régler.
2. Sur la page **Jour**, le sélecteur « Profil de la journée » propose « Habituel (…) » (selon le jour de la semaine) ou n'importe quel profil. Le choix ne vaut que pour ce jour.
3. Le lever, le coucher, le temps disponible, la détente et l'alerte « après le coucher » suivent le profil du jour. Les activités retirées par le profil disparaissent de ce jour.
4. Le **Récapitulatif** indique le profil habituel de chaque jour de la semaine.
5. Dans **Réglages**, les cartes « Profils de journée » et « Activités » se replient d'un tap ; chaque profil et chaque activité est une ligne repliée (nom, horaires, jours) qui se déplie d'un tap. Le résumé suit ce que tu tapes. Une erreur de saisie déplie la ligne concernée. La détente minimale a sa propre carte.
6. Supprimer un profil renvoie les jours qui l'utilisaient à leur profil habituel. Tout est conservé après fermeture de l'app. Le pliage lui-même n'est pas mémorisé après fermeture : au rouvrir, tout est replié.

Vérifié côté code (navigateur automatisé) : tous les points, la reprise des anciens réglages (lever et coucher repris dans les trois profils), et les tests des lots 1 à 3 bis.

### Lot 3 bis (« à reporter ») est fini quand, sur ton iPhone

1. Dans **Réglages**, chaque activité a une case « À reporter » (cochée par défaut pour le saxophone, le ménage et la concentration). La même case existe dans un bloc ponctuel.
2. Sur la page **Jour** (aujourd'hui ou un jour passé), la carte **Revue du jour** liste ce qui est « à reporter » et n'est pas fait, ou fait avec des sous-tâches non cochées. Elle est repliée pour aujourd'hui (tu l'ouvres dans le train) et ouverte d'office pour un jour passé.
3. Pour chaque ligne : **→ Demain** (ou **→ Jour suivant** sur un jour passé), **Autre jour…** (choix d'une date) ou **Abandonner**.
4. Un bloc non fait part vers le jour choisi comme bloc « sans heure » de même durée, avec ses sous-tâches non cochées, et la mention « reporté de lun 02/11 ». Il quitte le plan du jour d'origine. Un bloc fait garde sa place : seules ses sous-tâches non cochées partent (sur la même activité si elle est prévue ce jour-là).
5. Un bloc **Raté** a aussi un bouton **Reporter…**. La liste « Déjà traités » permet d'**Annuler** un report ou un abandon (la copie disparaît du jour cible).
6. Tout est conservé après fermeture de l'app.

Vérifié côté code (navigateur automatisé, écran d'iPhone, mode sombre) : tous les points, et les tests des lots 1 à 3 passent toujours.

### Lot 3 est fini quand, sur ton iPhone

1. Dans **Réglages**, chaque activité a une case « À confirmer » (cochée par défaut pour le saxophone et le ménage). Elle est masquée pour une activité « sans heure ».
2. Après l'heure de fin d'un bloc à confirmer, la carte **À confirmer** apparaît en haut du jour avec **Fait** et **Raté**. « Fait » enregistre les heures prévues ; « Raté » retire le bloc du plan et libère son temps (liste « Ratés », avec « Rétablir »). Pour un jour passé, tous les blocs à confirmer non pointés sont proposés.
3. Sous un bloc (tape dessus, ou « Détails » pour un bloc sans heure), la section **Sous-tâches** accepte autant de lignes que nécessaire : libellé + action courte, case à cocher, suppression. La progression (par exemple 3/8) s'affiche sur le bloc et dans la liste « Sans heure ».
4. Tout est conservé après fermeture de l'app.
5. L'encart **Détente avant le coucher** est affiché en permanence en haut du jour ; il passe en alerte sous le minimum réglé.

Vérifié côté code (navigateur automatisé, écran d'iPhone, mode sombre) : tous les points, et les tests des lots 1 et 2 passent toujours.

### Lot 2 est fini quand, sur ton iPhone

1. Dans **Réglages**, chaque activité (trajets, cours, saxophone, ménage, concentration…) se règle avec les mêmes champs : nom, jours, comportement (fixe, prévue, sans heure), début + fin ou début + durée. Le bouton « + » en ajoute une.
2. L'onglet **Jour** montre la journée en timeline avec le **temps disponible** entre deux blocs. L'onglet **Récapitulatif** montre la même chose pour chaque jour de la semaine type.
3. « + Bloc ponctuel » ajoute un rendez-vous pour ce jour seulement (fixe, prévu ou sans heure).
4. Le **chrono** (▶ Démarrer, ■ Arrêter) existe sur tous les blocs. Il enregistre l'heure réelle.
5. Si le trajet retour dure plus longtemps que prévu (arrêt du chrono à 17:50 au lieu de 17:15), le saxophone et le ménage glissent à la suite. Un bloc « sans heure » (concentration) se lance quand tu veux et pousse la suite.
6. Tout est conservé après fermeture de l'app.

Vérifié côté code (navigateur automatisé, écran d'iPhone, iPad, mode sombre, hors ligne) : tous les points, ainsi que les migrations depuis les versions précédentes.

### Lot 1 est fini quand, sur ton iPhone

1. L'app s'ouvre depuis l'adresse GitHub Pages et s'ajoute à l'écran d'accueil (plein écran).
2. Les valeurs de départ s'affichent en 24 h (Récapitulatif, puis Réglages).
3. Tu modifies une heure (en tapant par exemple `0653`), tu enregistres, tu fermes complètement l'app, tu la rouvres : la valeur est conservée.
4. Une heure invalide (`25h`, `12:60`) est refusée avec un message sous le champ, sans rien enregistrer.
5. Tu peux ajouter, modifier et supprimer un rendez-vous régulier, régler les jours de saxophone, la fréquence du ménage et le plancher de détente.

Vérifié côté code (navigateur automatisé, écran d'iPhone, mode sombre, hors ligne) : points 2 à 5 et fonctionnement hors ligne. Le point 1 et le comportement du clavier iPhone restent à vérifier par toi.

## Décisions prises

- Heures saisies et affichées en 24 h (`HH:MM`). Plus de fourchettes : l'arrivée et le départ du travail sont les heures réelles du trajet aller (fin) et du trajet retour (début), saisies à la main ou avec le chrono.
- Nom du dépôt : `PlanDuJour`, public. Hébergement : GitHub Pages.
- Fichiers : `index.html` (code, style et script), `manifest.json`, `sw.js`, icônes.
- **Un seul modèle d'activité** (voir CONVENTIONS §13) : plus d'éditeurs séparés pour le saxophone, le ménage ou les rendez-vous réguliers. Le mensuel et le « tous les N jours » sont abandonnés.
- **Valeurs de départ abandonnées par l'utilisateur** (3 novembre 2026) : depuis la 0.19.0 il a réinitialisé l'app (réglages vierges : aucune activité, un profil « Journée » à heures libres) et ne s'en sert plus. Il n'y a donc **pas de blocs de trajet par défaut** dans son usage ; ses activités sont celles qu'il crée lui-même. Pour mémoire, les valeurs d'origine étaient : trajet aller 06:30–07:30, trajet retour 16:00–17:15 (lun.–ven., heure fixe) ; cours de saxophone mercredi 19:00 et orchestre vendredi 19:30 (1 h supposée, heure fixe) ; saxophone 15 min à 17:15 (souple, tous les jours sauf mercredi et vendredi) ; ménage 30 min à 17:30 (souple, lundi et jeudi) ; concentration 1 h 30 sans heure (lun.–ven.). Le code garde `defaultSettings()` pour un tout premier lancement (voir CARNET du 3 novembre 2026).
- Le week-end est géré comme les autres jours (les activités choisissent leurs jours).
- Un bloc « sans heure » n'a pas de place dans la timeline tant qu'il n'est pas lancé ; il est listé avec le plus grand temps disponible. Le chrono est un chrono qui monte, avec la durée prévue en repère.
- Un seul bloc tourne à la fois : en démarrer un arrête le précédent.

## À valider

*Les points ci-dessous qui parlent de valeurs de départ ou « inventées » (lever du télétravail, coucher du dimanche, durée du ménage, durée du cours de saxophone et de l'orchestre, jours et heure du ménage) sont obsolètes depuis la 0.19.0 : l'utilisateur a réinitialisé l'app et règle lui-même ses valeurs.*

- Congé : « dernier jour de travail » = dernier jour du lundi au vendredi avant le début de la période ; « reprise » = premier lundi–vendredi après la fin. Les jours fériés ne sont pas connus de l'app.
- Dernier lever et coucher de reprise du profil Congé : 05:45 et 22:00 pour démarrer (à régler).
- Lever du télétravail (06:45) et coucher du dimanche (22:00) : valeurs de départ à régler.
- Plancher de détente : 30 min par défaut, ou autre valeur.
- Durée du ménage : 30 min par défaut, valeur inventée pour démarrer.
- Durée du cours de saxophone et de l'orchestre : non renseignées, 1 h supposée en attendant (modifiable dans Réglages).
- Jours et heure du ménage : lundi et jeudi à 17:30 par défaut, valeurs inventées pour démarrer.
- Sous-tâches : propres à chaque jour (pas de liste récurrente) ; à confirmer à l'usage.
- Report : un bloc non fait revient en bloc « sans heure » sur le jour cible (pas de nouvelle heure) ; à confirmer à l'usage. Les réglages déjà enregistrés avant la 0.5.0 reçoivent « à reporter » coché pour saxophone, ménage et concentration.

## À revoir plus tard

- Les propositions de coupe automatiques (ménage, « temps d'app », détente) du cahier initial sont abandonnées : l'app signale le débordement sans rien proposer. À reprendre si le besoin revient.
- Catégories pour les statistiques : pas créées ; regroupement par nom d'activité en attendant.
- Les deux champs de fourchette sont limités à des heures du même jour ; pas de coucher après minuit.
- Week-end : non planifié en version 1 (les jours de saxophone peuvent déjà inclure sam. et dim.).
- Un bloc n'est jamais coupé en deux.
- Pas de glisser-déposer.
- Le chrono tourne à la minute ; le bloc « en cours » se rafraîchit toutes les 15 secondes.
- Report : pas de « prochain jour prévu » automatique pour une activité récurrente (demain par défaut, ou une date choisie) ; pas de report en chaîne annulable de bout en bout.
- Statistiques : seul le temps réel par activité est affiché. Temps prévu, nombre de faits / ratés / reportés / abandonnés et détente moyenne sont conservés dans les données mais non affichés (non souhaités pour l'instant).
- Import : pas de fusion de deux appareils (remplacement seulement).
- Profils : un seul congé à la fois n'est pas imposé ; si deux périodes se chevauchent, la première de la liste gagne. Si un jour appartient à deux profils, le premier de la liste gagne (pas d'alerte). Pas de profil par date récurrente (ex. télétravail tous les 15 jours).
- Rappels et alarmes : export `.ics` à étudier.


## Lot 5 : sous-activités chronométrées (0.13.1) — livré, à valider sur appareil
Fini quand : sous-activités créées en Réglages, chrono par sous-activité dans le bloc, temps à la main sur un autre jour, Stats avec détail. Test : test_lot10.js.

## Lot 5 bis : chrono sur les sous-tâches libres du jour — abandonné
Décision de l'utilisateur (2 novembre 2026) : remplacé par les sous-activités cochables (0.22.0).


## Lot 6 : catégories et suivi du temps de travail (0.13.1) — livré, à valider sur appareil
Fini quand : catégories créées en Réglages et affectées aux activités et blocs, barre « Travail du jour » vs 7 h 42, Stats semaine et mois avec écart, week-ends travaillés visibles. Test : test_lot11.js.
À valider : catégories de départ (Trajets non comptés comme travail), cible 7 h 42 du lundi au vendredi, travail du soir (pas de repère d'heure pour l'instant : visible par le total du jour).


## Lot 7 : calendrier (0.13.1) — livré, à valider sur appareil
Fini quand : export .ics ajouté à Calendrier depuis la feuille de partage ; raccourci iOS « Plan du jour RDV » configuré ; import des RDV par le presse-papiers. Test : test_lot14.js.
À valider : l'option « Calendrier » dans la feuille de partage de l'iPhone ; le raccourci (à créer par l'utilisateur).

## Lot 8 : présence au travail (0.14.0) — livré, à valider sur appareil
Carte « Présence au travail » dans l'onglet Jour : boutons « Je suis arrivé », « Pause », « Reprise », « Je pars », saisie manuelle de l'arrivée, du départ et des pauses, heure de départ conseillée (pour atteindre 7 h 42). La présence est un chrono à part, en parallèle des activités. À valider : le calcul (présence + travail hors présence, sans double comptage) et la pause.

## Lot 9 : tâches habituelles (0.15.0) — livré, à valider sur appareil
Réglages > « Tâches habituelles » : modèles (nom, catégorie, heure, durée, à reporter, parallèle, ne pas exporter, rappel). Menu « Modèle » en haut du formulaire de création d'un bloc ponctuel : choisir un modèle préremplit les champs, tout reste modifiable. Les blocs ponctuels ont désormais aussi « en parallèle » et « ne pas exporter ».

## 0.15.1 — recherche d'une tâche et « à confirmer » dans les modèles — livré, à valider sur appareil
Champ « Rechercher une tâche » en haut de l'onglet Jour : liste toutes les occurrences (jours enregistrés passés, aujourd'hui et 60 jours à venir) avec heure et état (fait, raté, reporté, prévu, non fait) ; « Ouvrir » affiche le jour. Les modèles de tâches ont maintenant l'option « à confirmer ».

## 0.15.2 — correctif : activité sans heure à sous-activités — livré, à valider sur appareil
Une fois une sous-activité terminée, l'activité passait en « faite » et sa liste de sous-activités disparaissait de l'onglet Jour (les temps restaient enregistrés). Elle reste maintenant dans la carte « Sans heure », avec le temps déjà fait, pour enchaîner la suivante.

## 0.15.3 — tâches habituelles repliables et triées — livré, à valider sur appareil
Chaque tâche habituelle est repliée au départ (nom, catégorie et durée dans le résumé) ; la liste est triée par catégorie (ordre des catégories, « sans catégorie » en dernier) puis par nom, avec un titre par catégorie. Le tri s'applique à l'ouverture et à l'enregistrement, pas pendant la saisie.

## 0.15.4 — tri des catégories et des activités dans Réglages — livré, à valider sur appareil
Catégories triées de A à Z. Activités groupées par catégorie (un titre par catégorie, « Sans catégorie » en dernier) puis triées par nom. Comme pour les tâches habituelles, le tri se fait à l'ouverture et à l'enregistrement, pas pendant la saisie.

## 0.15.5 — un bloc par sous-activité dans la frise — livré, à valider sur appareil
Une activité à sous-activités n'est plus affichée comme une seule plage du premier au dernier chrono : chaque temps chronométré a son propre créneau (« Concentration · Dossier A »). Les alertes de chevauchement et le temps disponible se calculent sur ces créneaux, donc plus de fausse alerte quand une autre tâche a eu lieu entre deux sous-activités.

## 0.16.0 — Récap par sous-tâche, présence et blocs fixes dans les Stats — livré, à valider sur appareil
Récap : un créneau par temps chronométré (« Concentration · Dossier A »), et les noms des sous-tâches sous l'activité (semaine type, activités sans heure). Stats : un bloc à heure fixe passé, sans « à confirmer », ni raté ni reporté, est compté à sa durée prévue même sans chrono (rendez-vous, trajets), donc les catégories comme « Perso » apparaissent ; carte « Présence au travail » (temps net, en parallèle, non ajouté aux totaux par activité). À valider : le comptage automatique des trajets et rendez-vous (marquer « Raté » ce qui n'a pas eu lieu).

## 0.16.1 — correctif : la présence compte dans le « Travail » des Stats — livré, à valider sur appareil
Le décompte « Travail sur 7 h 42 » des Stats ignorait la présence encore ouverte (aujourd'hui). Elle est maintenant comptée en direct, avec le détail « présence / activités de travail hors présence » dans la carte Travail (et par jour en vue semaine). La carte séparée « Présence au travail » est supprimée.

## 0.17.0 — le temps de travail = la présence (badgeuse) — livré, à valider sur appareil
En haut des Stats et dans la barre du jour : uniquement le temps de présence (net des pauses, en direct pour aujourd'hui) face aux 7 h 42, avec l'écart. Plus aucun ajout des activités ni des tâches. Un jour passé dont le départ n'a pas été saisi est compté 0 et marqué « départ non saisi ». Le reste des Stats (par catégorie, par activité) est inchangé.

## 0.17.1 — Récap : plus de carte « Sans heure » en semaine réelle — livré, à valider sur appareil
La carte « Sans heure » reste dans la semaine type (rappel de ce qui est prévu sans heure) mais disparaît de la semaine réelle, où seuls les temps réellement chronométrés apparaissent.

## 0.17.2 — Calendrier : les rendez-vous importés ne sont plus réexportés — livré, à valider sur appareil
Les rendez-vous importés depuis le calendrier sont marqués « Vient de mon calendrier » et ne partent plus jamais à l'export. La case existe dans l'éditeur d'un bloc ponctuel, pour marquer à la main ceux importés avant cette version. Usage prévu : exporter dans un calendrier dédié « Plan du jour » (choisi à l'ajout) que le raccourci d'import ne lit pas. Point ouvert : un code unique par événement pour la mise à jour réciproque (voir CARNET.md).

## 0.18.0 — Calendrier : codes pour retrouver un événement après un changement — livré, à valider sur appareil
Fini quand : (1) ce que l'app exporte porte un code dans le champ Notes (`PDJ-p-<id>` pour un bloc ponctuel, `PDJ-a-<activité>-<jour>` pour une occurrence d'activité) ; si tu changes l'heure, le jour ou le nom d'un bloc exporté dans Calendrier, l'import suivant le **met à jour** dans l'app au lieu de créer un doublon ; (2) ce qui vient du calendrier est retrouvé par sa **date de création**, si le raccourci la renvoie ; (3) les événements du calendrier dédié « Plan du jour » sans code sont ignorés.
Le raccourci iOS « Plan du jour RDV » doit être modifié pour renvoyer calendrier, date de création et notes (voir CONVENTIONS §31). Tests : `tests/test_calendrier.py` (33 vérifications).

## 0.18.1 — Tout est replié au départ — livré, à valider sur appareil
Fini quand, à l'ouverture de l'app : sur la page du jour, « Présence au travail », « Sans heure » (maintenant une carte repliable, avec le nombre de tâches dans le titre) et « Revue du jour » (même pour un jour passé) sont fermées ; dans Réglages, aucune carte ni ligne n'est dépliée. Un tap sur le titre déplie ; l'état déplié est gardé tant que l'app reste ouverte (pas après fermeture). Le Récap garde sa carte « Sans heure » en semaine type, non repliable. Tests : `tests/test_pliage.py` (10 vérifications).

## 0.19.0 — Réinitialisation (remplace « Rétablir les valeurs de départ ») — livré, à valider sur appareil
Fini quand, en bas de Réglages, « Réinitialiser… » ouvre un panneau avec deux choix : **Tout effacer** (réglages vierges : aucune activité, catégorie, tâche habituelle ni titre ignoré ; un seul profil « Journée » à heures libres, tous les jours ; aucun congé ; plus tous les jours) ou **Effacer seulement les jours** (réglages gardés). Confirmation obligatoire en tapant EFFACER (la casse n'a pas d'importance) ; un mot incorrect n'efface rien. **Définitif : aucune copie de sécurité** ; les anciennes copies d'import sont effacées aussi. L'app reste vierge après fermeture et réouverture. Tests : `tests/test_reinitialisation.py` (22 vérifications).
À valider : la cible de travail reste 7 h 42 (valeur obligatoire) ; modifiable dans « Catégories et travail ».

## 0.19.1 — Export vers Calendrier : seulement les blocs avec rappel — livré, à valider sur appareil
Décision de l'utilisateur : l'app devient l'outil principal ; on n'exporte vers Calendrier que les tâches pour lesquelles on veut un rappel. L'export ne retient plus que les activités et blocs ponctuels dont le champ « Rappel dans Calendrier » est réglé (« à l'heure » compte). Un bloc sans rappel, un trajet (`noCal`) ou un rendez-vous venu du calendrier (`fromCal`) n'est jamais exporté. Sans aucun bloc avec rappel sur la période, le message l'explique. L'import depuis le calendrier est inchangé. À valider : que le fichier `.ics` s'ajoute à Calendrier (l'aperçu sans option vu sur l'iPhone reste inexpliqué : hypothèse d'un ancien fichier). Tests : `tests/test_calendrier.py` (37 vérifications).
À valider sur l'iPhone (0.18.0) : que « Date de création » est bien renseignée pour un événement du calendrier et ne change pas quand on le modifie ; que rouvrir un `.ics` de même code dans le calendrier « Plan du jour » met l'événement à jour au lieu de le dupliquer.

## 0.20.0 — Export par case à cocher, import retiré — livré, à valider sur appareil
Décision de l'utilisateur : on n'importe plus, on exporte seulement, avec une case à cocher. Case « Exporter vers Calendrier » (`toCal`, décochée par défaut) sur les activités, les tâches habituelles et les blocs ponctuels ; le rappel devient facultatif. Retirés : import (zone de collage, bouton, raccourci), « Titres à ignorer », `fromCal`, `calKey`, `noCal`. À valider : l'ajout du `.ics` dans Calendrier après un export d'un seul bloc coché. Tests : 48 vérifications (`test_calendrier` 16, `test_pliage` 10, `test_reinitialisation` 22).

## 0.21.0 — Regroupements par catégorie en menus repliables — livré, à valider sur appareil
Fini quand : (1) sur la page du jour, la carte « Sans heure » contient un menu par catégorie (titre « Travail · 3 »), tous **fermés au départ**, dans l'ordre des catégories de Réglages (A à Z, « Sans catégorie » en dernier), les tâches triées par nom ; l'état déplié est gardé tant que l'app reste ouverte ; (2) dans Réglages, les catégories de « Activités » et de « Tâches habituelles » sont des menus repliables, fermés au départ ; (3) « + Ajouter » ouvre « Sans catégorie » et montre la nouvelle ligne ; une erreur de saisie ouvre le menu concerné. Demande de l'utilisateur, décision « fermé pour libérer la vision globale ». Tests : `tests/test_regroupements.py` (26 vérifications) ; au total 74 vérifications passent (16 + 10 + 22 + 26).
À valider : le coût en taps sur la page du jour (carte, puis catégorie) ; le changement de catégorie d'une ligne ne la déplace qu'à l'enregistrement (voir CONVENTIONS §35).

## 0.22.0 — Sous-activités cochables — livré, à valider sur appareil
Fini quand : dans « Sans heure » et dans le panneau d'un bloc, chaque sous-activité a une case « fait » propre au jour ; arrêter son chrono (ou passer à une autre sous-activité) ou saisir un temps à la main la coche d'office ; on peut la cocher ou la décocher à la main (décocher garde le temps) ; la progression « n/m » s'affiche dans « Sans heure » ; un jour passé affiche aussi les cases, sans chrono. Demande de l'utilisateur : des tâches quotidiennes à cocher **et** chronométrer. Tests : `tests/test_cochables.py` (23 vérifications) ; au total 97 vérifications passent (16 + 10 + 22 + 26 + 23).
À valider : la coche d'office à la saisie manuelle d'un temps (choix fait pour économiser des taps) ; le lot 5 bis est en suspens.

## 0.23.0 — Catégories en arbre — livré, à valider sur appareil
Fini quand : dans Réglages > Catégories, chaque catégorie se range « Dans » une autre (jusqu'à 8 niveaux, un seul parent) ; les listes, « Sans heure » et les Stats affichent le chemin « Pro › RH » ; supprimer une catégorie remonte ses enfants ; les données invalides sont réparées. Tests : `tests/test_arborescence.py` (13 vérifications) ; 110 au total.
Écart avec le plan initial : on réutilise les catégories comme nœuds de l'arbre (pas de table séparée) ; pas de racines Pro / Perso / Trajets imposées ni de migration automatique ; l'utilisateur crée son arbre.

## 0.23.1 — Statuts Travail / Perso / Hors et arbre en menus imbriqués — livré, à valider sur appareil
Fini quand : dans Réglages > « Catégories et travail », (1) trois menus **Travail · n**, **Perso · n**, **Hors · n**, fermés au départ, chacun avec une pastille de couleur ; (2) chaque catégorie est un menu qui contient son éditeur (nom, « Dans », statut, ✕) et ses sous-catégories, jusqu'à 8 niveaux, avec un trait de couleur par statut ; (3) le **statut** se choisit sur la catégorie de niveau supérieur seulement : les sous-catégories l'héritent (case grisée « Statut (hérité) »), donc aucun mélange possible ; (4) « Hors » = ni travail ni perso (trajets) et sert aussi aux activités sans catégorie ; (5) une ligne modifiée reste en place jusqu'à l'enregistrement, puis se range ; (6) « + Catégorie » crée une racine Perso et ouvre le menu ; supprimer une catégorie laisse ses sous-catégories un niveau plus haut. La case « Travail » est remplacée par ce statut (une ancienne case cochée donne Travail, décochée donne Perso, la catégorie de départ « Trajets » donne Hors). Les Stats « Par catégorie » étiquettent « · travail » et « · hors ». Tests : `tests/test_statuts.py` ; l'étiquette « · travail » / « · hors » des Stats est remplacée en 0.24.0 par l'arbre.
À valider sur l'iPhone : lisibilité de l'arbre à plusieurs niveaux, coût en taps pour éditer une catégorie (menu, puis ligne), couleurs en mode clair et sombre.

## 0.24.0 — Stats en arbre repliable — livré, à valider sur appareil
Fini quand, dans l'onglet **Stats** (jour, semaine ou mois), la carte « Par catégorie » montre : (1) trois menus **Travail**, **Perso**, **Hors**, toujours présents, fermés au départ, avec leur **total à droite** (somme de leurs catégories de niveau supérieur) ; un statut sans temps affiche 0 min et n'a rien à déplier ; (2) dedans, un menu par catégorie, imbriqué comme dans Réglages, avec **son total** (ses activités plus ses sous-catégories) ; (3) au bout de chaque branche, les **activités** (durée, barre = part de la catégorie) et leurs **sous-activités** ; (4) une activité sans catégorie, ou dont la catégorie a été supprimée, est dans **Hors › Sans catégorie** (en dernier) ; (5) une catégorie sans temps sur la période n'apparaît pas ; (6) l'état déplié est gardé tant que l'app reste ouverte (changement de jour, semaine, mois compris), pas après fermeture. La somme Travail + Perso + Hors égale le total des activités : aucun temps n'est compté deux fois. La carte « Par activité » (classement à plat) et la carte « Présence au travail » (badgeuse, cible 7 h 42) sont inchangées. Tests : `tests/test_stats_arbre.py` (25 vérifications), contrôle négatif fait ; au total 169 vérifications passent.
Validé sur l'iPhone par l'utilisateur (3 novembre 2026, liste de contrôles). Décision : on garde les deux cartes, « Par catégorie » (arbre) et « Par activité » (à plat).

## 0.25.0 — Rappel de sauvegarde — livré, à valider sur appareil
Fini quand : (1) sur la page du jour, un bandeau **« Pense à sauvegarder tes données »** apparaît quand des modifications ne sont pas sauvegardées depuis au moins N jours (7 par défaut), avec la date de la première modification, la date de la dernière sauvegarde (ou « aucune ») et deux boutons : **Exporter maintenant** (même export que dans Réglages) et **Plus tard** (le bandeau revient demain) ; (2) dans **Réglages › Sauvegarde**, un résumé (« Dernière sauvegarde : … ; modifications non sauvegardées depuis … ») et un choix du délai : Jamais, 3, 7, 14 ou 30 jours, appliqué tout de suite sans « Enregistrer » ; (3) une **modification** = une saisie sur la page du jour ou l'enregistrement des réglages ; ouvrir l'app ne compte pas, donc une app qu'on n'a pas touchée ne réclame rien ; (4) **exporter** (bandeau ou Réglages) remet le compte à zéro ; annuler la feuille de partage ne compte pas comme une sauvegarde ; (5) **importer un fichier en remplaçant tout** remet le compte à zéro (l'appareil est identique au fichier), **réglages seulement** ou **effacer les jours** comptent comme une modification ; **tout effacer** efface aussi l'état de sauvegarde ; (6) l'état est propre à chaque appareil et n'entre jamais dans le fichier exporté ; une app déjà utilisée avant la 0.25.0 commence le compte à la première ouverture. Tests : `tests/test_sauvegarde.py` (50 vérifications), deux contrôles négatifs faits ; au total 219 vérifications passent (voir 0.25.1 pour le bandeau).
Tests iPhone faits le 3 novembre 2026 : « ça semble fonctionner correctement » ; le bandeau, qui demande au moins 3 jours de modifications non sauvegardées, reste à voir apparaître ; iPad à faire. À valider : la feuille de partage (« Enregistrer dans Fichiers ») compte bien comme une sauvegarde même si on choisit un autre emplacement (l'app ne peut pas le savoir) ; le délai de 7 jours est-il le bon .

## 0.25.1 — Bandeau de sauvegarde sur tous les onglets — livré, à valider sur appareil
Décision de l'utilisateur (3 novembre 2026). Fini quand le bandeau « Pense à sauvegarder tes données » est visible en tête de **Jour, Récapitulatif, Stats et Réglages** dès que le délai est atteint ; « Plus tard » et « Exporter maintenant » le cachent partout, depuis n'importe quel onglet ; changer le délai dans Réglages le met à jour tout de suite ; il suit le changement de jour (vérifié toutes les 15 secondes). Tests : `tests/test_sauvegarde.py` (59 vérifications), contrôle négatif fait ; au total 228 vérifications passent.

## 0.25.2 — Demande de stockage persistant — livré, à valider sur appareil
Décision de l'utilisateur (3 novembre 2026), après vérification des sources de WebKit : l'app est ouverte depuis l'icône de l'écran d'accueil sur l'iPhone et l'iPad (donc hors du plafond de 7 jours de Safari). Fini quand, au démarrage, l'app demande au système de ne pas supprimer ses données pour faire de la place, et que **Réglages › Sauvegarde** affiche le résultat : « accordée », « non accordée par le système » (avec le conseil d'exporter régulièrement) ou « non disponible sur cet appareil ». La demande n'est faite qu'une fois par ouverture, sans action de l'utilisateur ; une erreur ou l'absence de l'interface ne casse rien. Ce n'est pas une garantie (WebKit accorde selon des critères) : l'export reste la vraie sauvegarde. Tests : `tests/test_stockage.py` (14 vérifications, système simulé), contrôle négatif fait ; au total 242 vérifications passent.
À valider sur l'iPhone et l'iPad : quel état s'affiche (accordée ou non).

## 0.25.3 — Tâches « sans heure » refaisables plusieurs fois par jour — livré, à valider sur appareil
Décisions de l'utilisateur (3 novembre 2026) : après ■, la tâche reste dans « Sans heure » avec le temps fait aujourd'hui ; chaque ▶ ouvre un nouveau passage ; chaque passage a son créneau dans la frise et se cumule dans les Stats ; ça vaut pour **toutes** les tâches sans heure sans sous-activité (activités de Réglages et blocs ponctuels), sans case à cocher à régler ; pas de case « fait » (le chrono prouve que c'est fait) : on affiche « N passages · durée ». Pour nommer un passage (ex. le dossier traité), on utilise les sous-tâches libres du jour, qui n'ont pas de temps propre. Les tâches à sous-activités gardent leur fonctionnement (l'utilisateur n'en a pas pour l'instant).
Fini quand, sur l'iPhone : ▶ puis ■ sur une tâche sans heure la laisse dans « Sans heure » avec sa durée ; un second ▶ crée un second passage (« 2 passages ») ; la frise montre un créneau par passage ; Stats additionne ; Détails permet d'ajouter ou supprimer un passage à la main et « Effacer les passages ».

## 0.26.0 — Ligne « maintenant » — livré, à valider sur appareil
Demande de l'utilisateur (3 novembre 2026) : un curseur qui avance avec l'heure, pour se situer par rapport aux blocs et aux temps libres. Décisions : une ligne (pas une barre de progression) sur la frise du jour **et** dans le Récap de la journée courante ; la page se place sur la ligne à l'ouverture et au retour sur « aujourd'hui », puis il défile librement ; rien avant le lever, après le coucher ni sur un autre jour ; pas de grisé du passé.
Fini quand, sur l'iPhone : une ligne rouge avec l'heure suit le temps sur la frise (mise à jour toutes les 15 secondes) ; à l'ouverture l'écran est centré dessus ; on peut défiler sans que la page revienne ; « Maintenant » apparaît dans le Récap, entre les bons blocs.

## 0.26.1 — Toucher « Jour » recentre sur la ligne — livré, à valider sur appareil
Demande de l'utilisateur (3 novembre 2026) : l'app reste ouverte des heures ; toucher l'onglet « Jour » doit recentrer l'écran sur la ligne « maintenant ». Vaut depuis un autre onglet comme depuis « Jour » lui-même, seulement si le jour affiché est aujourd'hui.

## 0.27.0 — Export vers Calendrier du jour même — livré, à valider sur appareil
Demande de l'utilisateur (3 novembre 2026) : tout se met à jour dans l'app, donc le jour même doit aussi être exportable (la 0.13.3 l'avait retiré). Décisions : périodes « Aujourd'hui » et « 7 jours à partir d'aujourd'hui » ajoutées à « Demain » et « 7 jours à partir de demain » ; uniquement dans Réglages › Calendrier ; contenu = plan actuel de l'app (blocs terminés à leurs heures réelles, bloc en cours jusqu'à maintenant, blocs à venir à leur heure recalée), seuls les blocs cochés ; une tâche sans heure à passages = un événement par passage ; réexporter doit mettre à jour (mêmes identifiants), un bloc retiré du plan reste dans Calendrier.
Fini quand, sur l'iPhone : exporter « Aujourd'hui », l'ajouter à Calendrier, changer un bloc dans l'app, réexporter : l'événement est mis à jour et non dupliqué (**à confirmer sur iOS**, non testable ici).

## 0.28.0 — Envoi vers l'app Raccourcis (plan B du .ics) — livré, à valider sur appareil
Constat de l'utilisateur (3 novembre 2026) : ni la feuille de partage ni l'enregistrement dans Fichiers ne propose Calendrier pour le fichier `.ics`. Décisions : passer par l'app Raccourcis (pas par le Mac) ; agenda dédié « Plan du jour » (existe déjà) vidé puis recréé à chaque envoi ; rappel fixe à l'heure de l'événement. Bouton « Envoyer vers Raccourcis » dans Réglages › Calendrier (le bouton .ics reste). Procédure du raccourci : `RACCOURCI.md`.
Fini quand, sur l'iPhone : le raccourci « Plan du jour » est construit ; « Envoyer vers Raccourcis » ouvre Raccourcis (sinon lancer le raccourci à la main) ; les événements apparaissent dans l'agenda « Plan du jour » ; un second envoi les remplace sans doublon. **À confirmer** : ouverture du lien `shortcuts://` depuis l'app installée ; lecture des dates ISO par Raccourcis.

## 0.29.0 — Identifiant stable par événement envoyé à Raccourcis — livré et validé sur appareil (hors cas du bloc déplacé hors période)
Constat de l'utilisateur (3 novembre 2026) : le raccourci « supprimer puis recréer » (0.28.0) est validé sur appareil (second envoi sans doublon avec le vrai envoi de l'app), mais il efface à chaque envoi les réglages faits à la main dans Calendrier (alertes, lieu, délai de route). Décisions : chaque événement du JSON porte un `id` (le code de l'export `.ics`, entre crochets : `[PDJ-p-<id>]`, `[PDJ-a-<activité>-<jour>]`, avec `-<rang>` pour un passage) que le raccourci écrit dans les Notes ; à chaque envoi il retrouve l'événement (Notes **contient** l'id), le met à jour (titre, début, fin) ou le crée ; le plan de l'app l'emporte sur le titre et les heures modifiés à la main, le reste est conservé. Un bloc retiré du plan **n'est pas supprimé** de Calendrier ; sa détection (et une notification) est reportée à une version suivante (décision de l'utilisateur). Aucun événement coché : le raccourci n'est plus ouvert (toast « rien à envoyer »). Texte d'aide de Réglages › Calendrier corrigé.
Décision de l'utilisateur (3 novembre 2026, en construisant le raccourci) : l'agenda cible est **Travail** (plus d'agenda séparé « Plan du jour » pour les exports) ; l'étape « supprimer » a été retirée du raccourci (elle aurait effacé les vrais rendez-vous). Raccourci reconstruit et validé sur iPhone (3 novembre 2026) : second envoi sans doublon après changement dans l'app, alerte et lieu réglés à la main conservés. Le filtre de date de la recherche est obligatoire (l'utilisateur) : un bloc ponctuel déplacé hors de la période envoyée serait recréé (non testé). L'action « Ouvrir Calendrier » en fin de raccourci est voulue (réglage manuel d'un second rappel ou de l'adresse).
Fini quand, sur l'iPhone : le raccourci est reconstruit selon `RACCOURCI.md` ; un envoi crée les événements avec leur id dans les Notes ; un second envoi après changement d'heure ou de titre dans l'app met l'événement à jour sans doublon ; une alerte ou un lieu réglé à la main dans Calendrier survit à l'envoi suivant. **Migration** : les événements créés par la 0.28.0 (ancien agenda « Plan du jour », sans id) sont à supprimer à la main. Tests : `tests/test_raccourcis.py` (19 vérifications), deux contrôles négatifs faits ; 334 vérifications.

## 0.30.0 — Nom d'un passage (dossier) — livré, à valider sur appareil
Demande de l'utilisateur (3 novembre 2026) : relancer une tâche « sans heure » pour des dossiers différents et pouvoir les distinguer (il y mettra un identifiant d'entreprise). Décisions : nom saisi **à l'activation (▶)**, facultatif, texte libre ; **pas de liste de suggestions** (trop de noms) ; temps cumulé **par nom dans les Stats**, rangé sous la tâche ; titre Calendrier « Tâche · Nom » ; nom corrigeable après coup dans le panneau du bloc ; les sous-tâches ne changent pas (elles restent pour décomposer finement une tâche).
Fini quand, sur l'iPhone : un champ « Dossier (facultatif) » est sous « ▶ Démarrer » dans « Sans heure » ; le nom s'affiche pendant le chrono et dans la frise ; Stats › la tâche › le nom avec son temps ; l'événement envoyé à Raccourcis s'appelle « Tâche · Nom » ; le panneau du bloc permet de corriger ou de vider le nom d'un passage. Les noms ne sont pas fusionnés au-delà des espaces superposés (« Dossier A » et « dossier a » restent deux lignes). Tests : `tests/test_noms_passages.py` (17 vérifications), trois contrôles négatifs faits (le premier avait révélé un test trop faible, renforcé) ; 351 vérifications.

## 0.31.0 — Temps restant avant le coucher et Récap rattrapé — livré, à valider sur appareil
Demandes de l'utilisateur (3 novembre 2026) : (1) dans le Récap, le témoin d'avancement de la journée est resté bloqué à 13 h 52 ; (2) sur « Jour », faire apparaître, avec l'heure, le temps restant entre l'heure exacte et le coucher.
(1) Cause identifiée dans le code : le Récap n'était rafraîchi que par la minuterie de 15 secondes et pas à l'ouverture de l'onglet ni au retour dans l'app après une mise en veille ; il montrait donc l'heure de son dernier affichage. Correctif : `refreshRecapNow` appelée à l'ouverture de l'onglet, au retour dans l'app (`visibilitychange`, `pageshow`) et par la minuterie. Cause du blocage constaté sur iPhone **non reproduite** : à confirmer sur appareil.
(2) Étiquette « 5 h 08 avant le coucher » sur la ligne « maintenant » de la frise, à côté de l'heure ; rien si le coucher est libre ou dépassé. Emplacement choisi par moi (la demande ne le précisait pas) : à valider.
Fini quand, sur l'iPhone : la ligne « maintenant » du Jour affiche l'heure et le temps restant jusqu'au coucher et il diminue ; le Récap montre l'heure courante dès qu'on ouvre l'onglet ou qu'on revient dans l'app. Tests : `tests/test_temps_restant.py` (10 vérifications), trois contrôles négatifs faits (le troisième refait, un premier motif n'avait rien modifié) ; 361 vérifications.

## 0.31.1 — App vierge dès le premier lancement — livré, à valider sur appareil
Demande de l'utilisateur (3 novembre 2026) : il ne veut **aucune valeur de départ** ; il avait demandé le bouton « Réinitialiser… » (0.19.0) parce que l'app n'était pas vierge. Au premier lancement (rien d'enregistré), si le stockage est illisible ou indisponible, l'app démarre maintenant avec `blankSettings()` (aucune activité, aucune catégorie, un profil « Journée » à heures libres), comme après « Réinitialiser… ». Messages adaptés : « App vierge… » (Jour et Récap) et « une app vierge est affichée » si les données sont illisibles.
Non touché : la lecture d'anciennes données (réglages des versions 1 et 2, exports sans catégories), car l'iPad en contient encore et la migration est dans la checklist iPad ; `defaultSettings()` reste dans le code pour cela et sert de fixture aux tests (`window.PDJ.defaultSettings`).
Fini quand, sur l'appareil : après « Réinitialiser… » **ou** sur une installation neuve, Réglages › Activités est vide, le Récap annonce « App vierge » et rien n'est enregistré avant d'appuyer sur « Enregistrer ». Tests : `tests/test_calendrier.py` (23 vérifications dont 2 pour des réglages illisibles ; 7 de plus qu’avant), `tests/test_temps_restant.py` enregistre les anciennes valeurs comme fixture ; contrôle négatif fait (l'ancien comportement fait échouer le test) ; 368 vérifications.

## 0.32.0 — Départ et retour de chez soi, lignes de repère — livré, à valider sur appareil
Demande de l'utilisateur (3 novembre 2026) : « à l'inverse du temps passé au travail », un « Je pars / Je rentre » (départ de chez lui, retour chez lui) qui n'affiche qu'une **ligne** comme Lever et Coucher ; mêmes lignes pour l'arrivée au travail, le départ du travail, le début et la fin de la pause. Décisions (réponses aux cinq questions) : deux boutons avec l'heure du moment et correction à la main, sur la page du Jour ; arrivée, pauses et départ du travail viennent de la présence existante (pas de nouvel enregistrement) ; les lignes coexistent avec les blocs (aucun trajet par défaut) ; **seulement réelles** (pas d'heure prévue dans les profils) ; frise **et** Récap (semaine réelle), pas d'export Calendrier ; aucun rattrapage du passé.
Réalisé : carte repliable « Départ et retour » (boutons **« Je pars de chez moi »** et **« Je rentre chez moi »**, champs de correction, vide = ligne retirée) ; champ additif `trip: { leave, home }` par jour ; `dayMarks` fournit les six lignes triées ; sur la frise la plage s'étend aux lignes et deux libellés trop proches sont décalés.
**Point de nom** : la carte « Présence au travail » a déjà un bouton « Je pars » qui enregistre le **départ du travail** ; les nouveaux boutons portent donc « de chez moi » pour ne pas être confondus. À valider ou à renommer.
Fini quand, sur l'iPhone : j'appuie sur « Je pars de chez moi », la ligne « Départ de chez moi HH:MM » apparaît sur la frise ; mes arrivée, pauses et départ du travail y apparaissent aussi ; « Je rentre chez moi » ajoute la dernière ligne ; le Récap du jour montre les mêmes lignes ; une heure corrigée à la main se redessine. Tests : `tests/test_reperes.py` (33 vérifications), quatre contrôles négatifs faits (4, 1, 1 et 3 échecs) ; 401 vérifications.

## 0.32.1 — Le temps disponible tient compte des lignes de repère — livré, à valider sur appareil
Anomalie signalée par l'utilisateur (4 novembre 2026), **oubli de ma part en 0.32.0** : lever 5 h 45, départ de chez lui 6 h 34, train 6 h 52 → l'app affichait 1 h 07 (lever → train) au lieu de couper au départ. Cause : les écarts sont calculés dans `buildDay` à partir des blocs seulement ; les lignes de repère étaient dessinées à part. Les tests de la 0.32.0 vérifiaient les lignes, pas les écarts autour d'elles.
Décisions de l'utilisateur : écart **systématique** entre deux éléments qui se suivent, qu'ils soient blocs ou traits (bloc–bloc, trait–bloc, bloc–trait, trait–trait, y compris Lever → premier trait et le trajet de chez soi au travail) ; l'écart entre le début et la fin d'une **pause terminée** est **grisé** (« pause ») au lieu de « disponible ».
Réalisé : `buildDay` balaie blocs et repères ensemble (`dayMarks`, instants) ; un repère qui tombe dans un bloc ne crée pas d'écart ; l'alerte « les blocs vont après le coucher » ne tient compte que des blocs ; `gap.pause` pour une pause terminée ; frise (« 45 min de pause », pointillé gris) et Récap (« pause », grisé). **Choix de ma part, à valider** : une pause **en cours** (début sans fin) n'est pas grisée, l'écart qui la suit reste « disponible » jusqu'à ce qu'on la termine.
Fini quand, sur l'iPhone : avec départ de chez moi, un bloc et une présence avec pause, la frise et le Récap montrent un écart entre chaque élément qui se suit (par exemple 49 min puis 18 min avant le train) ; la pause terminée est grisée ; une pause en cours ne l'est pas. Tests : `tests/test_reperes.py` (48 vérifications, 15 de plus) ; contrôles négatifs faits (écarts sans repères : 9 échecs ; pause jamais grisée : 5 ; pause en cours grisée : 1, après avoir renforcé le test ; repère pris pour un bloc : 1 ; libellé non grisé : 2) ; 416 vérifications.

## 0.32.2 — Libellé de repère sous un bloc court — livré, à valider sur appareil
Retour de validation de l'utilisateur (4 novembre 2026) : 0.30.0 non essayé ; 0.31.0, 0.31.1, 0.32.0 et 0.32.1 validés, y compris la pause en cours non grisée. Point 14 : il croyait la pause terminée non grisée ; les captures montrent qu'elle l'est (« 1 h 03 de pause » sur la frise, « pause » dans le Récap). Vrai défaut relevé : une minitâche de 4 min (11 h 59–12 h 03) est dessinée sur 22 px mini, donc le libellé « Début de pause 12:04 » passait sur le bloc.
Réalisé : dans la frise, le libellé d'un repère qui tombe dans la hauteur dessinée d'un bloc est décalé sous ce bloc. Le trait reste à l'heure exacte. Test : `test_bloc_court` dans `tests/test_reperes.py` (échoue sans le correctif, passe avec) ; 17 fichiers, 417 vérifications.
Fini quand, sur l'iPhone : une minitâche suivie d'un début de pause à quelques minutes ne se chevauche plus avec le libellé.

## 0.33.0 — Retirer une activité récurrente pour un jour — livré, à valider sur appareil
Demande de l'utilisateur (4 novembre 2026) : pouvoir supprimer le train un jour où il va au travail en voiture. Réalisé : bouton « Retirer pour ce jour » (activités récurrentes), ligne « Retiré ce jour · Rétablir », champ `removed` par jour, refus si heures réelles ou passages (CONVENTIONS §52). Récap toujours recalculé à l'ouverture.
Fini quand, sur l'iPhone : retirer « Trajet aller » pour demain le fait disparaître de la frise et du Récap de demain seulement, et « Rétablir » le ramène.

## 0.33.1 — Blocs courts côte à côte — livré, à valider sur appareil
Demande de l'utilisateur (6 novembre 2026) : les minitâches qui se chevauchent à l'écran doivent être placées côte à côte en décalé. Cause : un bloc est dessiné sur 22 px au moins, mais les colonnes de la frise (`layoutColumns`) ne comparaient que les heures réelles. Réalisé : `layoutColumns` compare les fins « dessinées » (`visualEnd`, mêmes constantes que le dessin). Les blocs éloignés gardent la pleine largeur. Tests : `test_blocs_courts_cote_a_cote` dans `tests/test_reperes.py` (échoue sans le correctif) ; 445 vérifications.
Fini quand, sur l'iPhone : une minitâche suivie à quelques minutes d'un autre bloc s'affiche à côté de lui, sans recouvrement.

## 0.34.0 — Choisir un jour dans le calendrier — livré, à valider sur appareil
Demande de l'utilisateur (6 novembre 2026) : caler des dates très à l'avance. Appui sur la date de l'onglet Jour = calendrier du système (CONVENTIONS §53). Onglet Jour seulement.
Fini quand, sur l'iPhone : un appui sur la date ouvre le calendrier et choisir un jour lointain y emmène.

## 0.38.0 — Bandeau « en cours » en bas de l'écran — livré, à valider sur appareil
Demande de l'utilisateur (17 novembre 2026) : le bloc en cours juste au-dessus du menu du bas, menu toujours visible, pas besoin sur les autres jours (CONVENTIONS §54). Onglet Jour, aujourd'hui seulement.
Fini quand, sur l'iPhone : un bloc en cours reste collé au-dessus des onglets pendant le défilement et « ■ Arrêter » l'arrête.

## 0.39.0 — « À confirmer » en bas de l'écran — livré, à valider sur appareil
Demande de l'utilisateur (17 novembre 2026) : « À confirmer » comme le bloc en cours, sinon il ne le voit pas au-dessus du reste (CONVENTIONS §55). Aujourd'hui seulement ; sur un jour passé le cadre reste dans la page.
Fini quand, sur l'iPhone : un bloc passé à confirmer apparaît au-dessus du bloc en cours, collé aux onglets, et « Fait » / « Raté » le retire.

## 0.40.0 — Recherche : prévu et fait distingués — livré, à valider sur appareil
Demande de l'utilisateur (18 novembre 2026) : distinguer le fait du prévu dans la recherche (CONVENTIONS §56). Deux groupes « Prévu » / « Fait ou passé », statuts colorés.
Fini quand, sur l'iPhone : chercher « Trajet » montre d'abord les occurrences prévues, puis les faites, ratées ou reportées, chacune avec son statut.

## 0.41.0 — Recherche déplacée dans le Récap, « Présence du jour » sous le profil, « Tâches » — livré, à valider sur appareil
Demande de l'utilisateur (23 novembre 2026) : (1) la barre de recherche quitte l'onglet Jour et passe dans le Récap ; (2) « Présence du jour » se place juste sous « Profil de la journée » ; (3) « Sans heure » devient « Tâches ».
Fini quand, sur l'iPhone : l'onglet Jour n'a plus de champ de recherche ; l'onglet Récap commence par « Rechercher une tâche… », taper 2 lettres liste Prévu / Fait ou passé, « Ouvrir » ramène sur l'onglet Jour à la date trouvée (recherche vidée) ; sur le Jour, la barre « Présence du jour » suit directement le sélecteur de profil, avant les cartes « Présence au travail » et « Départ et retour » ; la carte repliable s'intitule « Tâches · n » (et « Tâches » dans le Récap, semaine type).
Non changé : le choix « Sans heure » du comportement d'une activité dans Réglages (c'est le nom du mode, pas de la carte). Tests : `tests/test_recherche.py` adapté, `tests/test_ordre_jour.py` (7 vérifications) ; toute la suite passe.

## 0.41.1 — « Départ et retour » avant « Présence au travail » — livré, à valider sur appareil
Demande de l'utilisateur (23 novembre 2026) : inverser l'ordre des deux cartes. Page du jour : profil, « Présence du jour », « Départ et retour », « Présence au travail ». Test : `tests/test_ordre_jour.py`.

## 0.41.2 — Export Calendrier : « 7 jours à partir d'aujourd'hui » en premier choix — livré, à valider sur appareil
Demande de l'utilisateur (23 novembre 2026) : la liste « Période » de l'export Calendrier commence par « 7 jours à partir d'aujourd'hui », choisi au départ. Ordre : 7 jours dès aujourd'hui, Aujourd'hui, Demain, 7 jours dès demain. Test : `tests/test_export_jour.py`.

## 0.42.0 — Plusieurs tâches « sans heure » en même temps — livré, à valider sur appareil
Demande de l'utilisateur (24 novembre 2026) : lancer plusieurs chronos à la fois (coder et traiter des dossiers en même temps, par exemple). Réponses aux questions : les tâches sans heure se cumulent, chacune garde son temps complet, côte à côte sur la frise ; Pause et « Je pars » coupent tous les chronos sans heure.
Fini quand, sur l'iPhone : démarrer une tâche sans heure ne coupe plus les autres tâches sans heure ; une barre « en cours » par tâche, chacune avec son « Arrêter » ; pas d'alerte « chevauche » entre deux tâches sans heure ; changer de sous-activité d'une même tâche coupe la précédente de cette tâche seulement ; un bloc à heure fixe ou prévue en cours est toujours coupé quand on démarre une tâche sans heure. Test : `tests/test_chronos_simultanes.py` (15 vérifications).

## Prochains lots décidés (arborescence, 2 novembre 2026)
Décisions : arbre à plusieurs niveaux, **table unique à parent unique** (jamais plusieurs parents, sinon un temps serait compté deux fois) ; profondeur plafonnée à 8 ; **pas de racines imposées** ; le temps est enregistré au niveau le plus fin (activité ou sous-activité) ; le statut Travail / Perso / Hors est porté par la racine et hérité (0.23.1) ; le temps de travail réel vient de la présence ; une activité sans catégorie compte comme Hors.
- 0.23.0 : modèle de données, éditeur d'arbre, chemin « A › B » affiché. Livré.
- 0.23.1 : statuts et menus imbriqués dans Réglages. Livré.
- 0.24.0 : Stats en arbre repliable, un total à chaque niveau, plus les totaux Travail / Perso / Hors. Livré.
- 0.25.0 : rappel de sauvegarde. Livré.
- 0.25.1 : le bandeau de sauvegarde sur tous les onglets. Livré.
- 0.25.2 : demande de stockage persistant au démarrage. Livré.
- 0.25.3 : tâches sans heure refaisables plusieurs fois par jour (passages). Livré.
- 0.26.0 : ligne « maintenant » sur la frise et dans le Récap. Livré.
- 0.26.1 : toucher « Jour » recentre sur la ligne. Livré.
- 0.27.0 : export Calendrier du jour même, un événement par passage. Livré.
- 0.28.0 : envoi vers Raccourcis (agenda dédié). Livré.
- 0.29.0 : id stable par événement, mise à jour au lieu de recréer. Livré (raccourci à reconstruire).
- 0.30.0 : nom d'un passage (dossier) saisi au ▶, Stats par nom. Livré.
- 0.31.0 : temps restant avant le coucher sur la ligne « maintenant », Récap rattrapé à l'ouverture et au retour dans l'app. Livré.
- 0.31.1 : app vierge dès le premier lancement (plus de valeurs de départ). Livré.
- 0.32.0 : départ et retour de chez soi, lignes de repère sur la frise et dans le Récap. Livré.
- 0.32.1 : le temps disponible tient compte des lignes de repère, pause terminée grisée. Livré, validé sur iPhone (4 novembre).
- 0.32.2 : libellé d'un repère placé sous un bloc court (taille mini de 22 px). Livré, à valider.
- 0.33.0 : retrait d'une activité récurrente pour un seul jour. Livré, à valider.
- 0.33.1 : blocs courts qui se recouvrent à l'écran placés côte à côte. Livré, à valider.
- À venir (décidé) : détection des événements disparus du plan (notification).
- Avant la 1.0 : liste de contrôles sur appareil (iPhone puis iPad), période d'usage facultative d'environ deux semaines.

## 0.35.0 — synchronisation avec un compte — livré, à valider sur appareil

« Fini » veut dire, sur l'iPhone et l'iPad :

1. **Réglages › Synchronisation** : je saisis mon e-mail et mon mot de passe, « Se connecter » ; le compte et « Synchronisé à hh:mm:ss » s'affichent.
2. Je me connecte sur le second appareil : mes réglages et mes jours arrivent seuls.
3. Je saisis quelque chose sur un appareil (par exemple « Je pars » dans Départ et retour) : cela apparaît sur l'autre en moins de ~10 s, sans rien faire.
4. Réseau coupé : l'app reste utilisable, l'état affiche « Hors ligne » ; au retour du réseau, tout part.
5. « Se déconnecter » : mes données restent sur l'appareil, la synchro s'arrête.
6. Attention connue : « Réinitialiser… » et l'import d'un fichier s'appliquent aussi aux autres appareils connectés.

Vérifié côté code avec un faux serveur (`tests/test_sync.py`, 53 vérifications). **Non vérifié** : le vrai service Supabase. Règles : CONVENTIONS §54.

## 0.37.0 — la pause et le départ du travail coupent l'action en cours — livré, à valider sur appareil

« Fini » veut dire, sur l'iPhone et l'iPad :

1. Une tâche « sans heure » tourne (chrono lancé) : j'appuie sur **Pause** dans la carte Présence ; son chrono s'arrête à l'heure de la pause, qui démarre.
2. Je touche **Reprise** : la pause se termine, rien ne repart tout seul.
3. Même chose avec **Je pars** : le chrono en cours s'arrête à l'heure du départ.
4. Un bloc à heure fixe ou prévue dont le chrono tourne n'est pas coupé.
5. Saisie à la main : une pause (début) ou un départ saisi coupe à l'heure saisie une action démarrée avant ; une action démarrée après est laissée telle quelle.

Vérifié côté code (`tests/test_coupure_presence.py`, 16 vérifications, contrôle négatif fait). Règles : CONVENTIONS §56.

## 0.44.0 — temps restant avant le prochain événement — livré, à valider sur appareil

« Fini » veut dire, sur l'iPhone : la ligne « maintenant » du Jour affiche, à côté de l'heure, le temps restant jusqu'au prochain bloc ou repère de la journée (par exemple « 45 min avant « Saxophone » ») ; « … avant le coucher » seulement quand plus rien d'autre ne reste ; rien si plus rien ce jour-là. Vérifié côté code (`tests/test_temps_restant.py`, 13 vérifications). Règles : CONVENTIONS §59.

## 0.45.0 — demi-journée — livré, à valider sur appareil

Liste « Durée de la journée » (journée entière / demi-journée) sous le profil de la journée : la cible de présence du jour est divisée par deux. Test : `tests/test_demi_journee.py`.

## 0.46.0 — journée personnalisée — livré, à valider sur appareil

« Fini » veut dire, sur l'iPhone : dans « Durée de la journée », le choix « Journée personnalisée » affiche un champ « Cible de présence du jour, pauses retirées (h:min) » ; saisis 06:00, la barre « Présence du jour » affiche « / 6 h » et « Il reste… » suit. Le choix reste après fermeture de l'app ; repasser en journée entière ou demi-journée retire la cible. Test : `tests/test_journee_personnalisee.py`.

## 0.43.0 — identité visuelle « Forêt sombre » — livré, à valider sur appareil

Palette sombre propre à l'app (voir ARCHITECTURE, « Identité visuelle »).

## 0.47.0 — travail hors présence — livré, à valider sur appareil

« Fini » veut dire, sur l'iPhone : je lance une tâche « Travail » avant d'arriver au bureau, la barre « Travail du jour » avance et affiche « dont … hors présence » ; à l'arrivée, rien n'est compté deux fois ; les Stats affichent le même total face à la cible ; un trajet ou une activité Perso n'ajoute rien.

## 0.48.0 — sous-activités simultanées — livré, à valider sur appareil
Fini quand : deux sous-activités d'une même tâche sans heure tournent ensemble, chacune avec son « Arrêter » ; le temps de travail ne compte qu'une fois la durée commune. Test : `tests/test_chronos_simultanes.py`.

## 0.49.0 — « Je pars » envoie vers Raccourcis — livré, à valider sur iPhone
Fini quand : toucher « Je pars » ouvre Raccourcis avec les blocs cochés des 7 jours à partir d'aujourd'hui. Test : `tests/test_raccourcis.py`.

## 0.49.1 — barre des onglets fixe — livré, à confirmer sur iPhone
Fini quand : après plusieurs jours d'usage, la barre des onglets reste en bas.
