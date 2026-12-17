"""Tests : activités « Travail » faites hors présence comptées dans le temps de travail (0.47.0).
Lancer depuis la racine du dépôt :  PYTHONDONTWRITEBYTECODE=1 python3 tests/test_travail_hors_presence.py
Aucune donnée réelle.
"""
import sys
from datetime import datetime

from playwright.sync_api import sync_playwright

from test_calendrier import RESULTS, URL, check

# Réglages de test : une catégorie par statut, des activités sans heure, un trajet rangé par erreur en « Travail », un bloc Travail à heure fixe.
JS = """([jour, extra, now]) => {
  const s = PDJ.defaultSettings();
  s.categories = PDJ.cleanCats([{id:'w', name:'Travail', kind:'work'}, {id:'p', name:'Perso', kind:'perso'}, {id:'t', name:'Trajets', kind:'work'}]);
  const a = (id, name, cat) => ({id: id, name: name, days: [1,2,3,4,5,6,7], mode: 'free', entry: 'duration', start: null, duration: 1, children: [], cat: cat});
  s.activities = [a('i', 'Saisie test', 'w'), a('j', 'Autre test', 'w'), a('m', 'Loisir test', 'p'), a('r', 'Aller test', 't'), a('n', 'Trajet test', 'w')];
  if (extra.fixe) s.activities.push({id: 'f', name: 'Réunion test', days: [1,2,3,4,5,6,7], mode: 'fixed', entry: 'end', start: 1200, duration: 30, children: [], cat: 'w'});
  const d = Object.assign(PDJ.emptyDay(), extra.day || {});
  const days = {}; days[jour] = d;
  return PDJ.workReport(days, s, jour, jour, jour, now).days[0];
}"""

MARDI, SAMEDI = '2026-11-03', '2026-11-07'
PRES = {'start': 540, 'end': 720, 'pauses': []}   # 09:00–12:00


def seg(a, b):
    return [{'cid': '', 'start': a, 'end': b}]


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        pg = browser.new_page(viewport={'width': 390, 'height': 700})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.install(time=datetime(2026, 11, 10, 9))
        pg.goto(URL)
        run = lambda day, jour=MARDI, now=None, fixe=False: pg.evaluate(JS, [jour, {'day': day, 'fixe': fixe}, now])
        print('Travail hors présence (0.47.0)')

        r = run({'presence': PRES, 'segs': {'act:i': seg(360, 420)}})
        check('une activité Travail avant l’arrivée s’ajoute', r['minutes'] == 240 and r['outside'] == 60, r)
        r = run({'presence': PRES, 'segs': {'act:i': seg(510, 600)}})
        check('à cheval sur l’arrivée : seule la partie hors présence s’ajoute', r['minutes'] == 210 and r['outside'] == 30, r)
        r = run({'presence': PRES, 'segs': {'act:i': seg(600, 660)}})
        check('pendant la présence : rien n’est compté deux fois', r['minutes'] == 180 and r['outside'] == 0, r)
        r = run({'segs': {'act:i': seg(360, 420), 'act:j': seg(390, 450)}})
        check('deux tâches en parallèle : minutes comptées une fois', r['minutes'] == 90, r)
        r = run({'segs': {'act:m': seg(360, 420), 'act:r': seg(420, 480), 'act:n': seg(480, 540)}})
        check('Perso et trajets (nom ou catégorie) ne comptent pas', r['minutes'] == 0, r)
        r = run({'presence': {'start': 540, 'end': 720, 'pauses': [{'start': 600, 'end': 660}]}, 'segs': {'act:i': seg(615, 645)}})
        check('une activité Travail pendant une pause compte', r['minutes'] == 150 and r['outside'] == 30, r)
        r = run({'segs': {'act:i': seg(600, 660)}}, jour=SAMEDI)
        check('week-end : compté, sans cible', r['minutes'] == 60 and r['target'] == 0, r)
        r = run({'segs': {'act:i': seg(360, None)}}, now=400)
        check('un chrono en cours aujourd’hui compte en direct', r['minutes'] == 40, r)
        r = run({'segs': {'act:i': seg(360, None)}})
        check('un chrono oublié un autre jour n’est pas compté', r['minutes'] == 0, r)
        r = run({'real': {'act:i': {'start': 360, 'end': 390}}})
        check('une heure réelle saisie compte', r['minutes'] == 30, r)
        r = run({'presence': PRES}, fixe=True)
        check('un bloc Travail à heure fixe déjà passé compte', r['minutes'] == 210 and r['outside'] == 30, r)

        # Écran : chrono Travail avant l'arrivée.
        pg.evaluate("""() => {
          const s = PDJ.defaultSettings();
          s.categories = PDJ.cleanCats([{id:'w', name:'Travail', kind:'work'}]);
          s.activities = [{id: 'i', name: 'Saisie test', days: [1,2,3,4,5,6,7], mode: 'free', entry: 'duration', start: null, duration: 1, children: [], cat: 'w'}];
          const d = Object.assign(PDJ.emptyDay(), {segs: {'act:i': [{cid: '', start: 420, end: 480}]}});
          localStorage.setItem('plandujour.reglages', JSON.stringify(s));
          localStorage.setItem('plandujour.jours', JSON.stringify({version: 2, days: {'2026-11-10': d}}));
        }""")
        pg.reload()
        bar = pg.inner_text('.workbar')
        check('la barre « Travail du jour » montre 1 h dont 1 h hors présence', 'Travail du jour' in bar and 'hors présence' in bar, bar)
        check('aucune erreur JavaScript', not errs, errs)
        browser.close()
    bad = [n for n, ok in RESULTS if not ok]
    print('\n%d vérifications, %d échec(s)' % (len(RESULTS), len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
