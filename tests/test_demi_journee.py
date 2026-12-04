"""Tests : demi-journée (0.45.0). Le choix « Durée de la journée » divise par deux la cible de présence du jour (barre « Présence du jour », départ conseillé, Stats).
Lancer depuis la racine du dépôt :  PYTHONDONTWRITEBYTECODE=1 python3 tests/test_demi_journee.py
Aucune donnée réelle.
"""
import sys
from datetime import datetime

from playwright.sync_api import sync_playwright

from test_calendrier import RESULTS, URL, check, seed_defaults

MARDI = datetime(2026, 11, 3)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        pg = browser.new_page(viewport={'width': 390, 'height': 700})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.install(time=MARDI.replace(hour=9))
        pg.goto(URL)
        seed_defaults(pg)
        print('Demi-journée (0.45.0)')
        cible = pg.evaluate("() => PDJ.workReport({}, PDJ.defaultSettings(), '2026-11-03', '2026-11-03', '2026-11-03', null).days[0].target")
        demi = pg.evaluate("() => PDJ.workReport({'2026-11-03': Object.assign(PDJ.emptyDay(), {half: true})}, PDJ.defaultSettings(), '2026-11-03', '2026-11-03', '2026-11-03', null).days[0].target")
        check('la cible d’une demi-journée est la moitié', demi == round(cible / 2) and cible > 0, (cible, demi))
        pg.click('[data-day-nav=today]')
        check('le choix « Durée de la journée » est présent', pg.locator('#day-half').count() == 1)
        pg.select_option('#day-half', 'half')
        txt = pg.inner_text('.workbar')
        pg.select_option('#day-half', 'full')
        txt_full = pg.inner_text('.workbar')
        pg.select_option('#day-half', 'half')
        check('la barre affiche une cible différente en demi-journée', txt != txt_full, (txt, txt_full))
        pg.reload()
        check('le choix est conservé après rechargement', pg.eval_on_selector('#day-half', 'e => e.value') == 'half')
        pg.select_option('#day-half', 'full')
        check('retour à la journée entière', pg.eval_on_selector('#day-half', 'e => e.value') == 'full')
        check('aucune erreur JavaScript', not errs, errs)
        browser.close()
    bad = [n for n, ok in RESULTS if not ok]
    print('\n%d vérifications, %d échec(s)' % (len(RESULTS), len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
