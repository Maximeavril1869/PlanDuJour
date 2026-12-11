"""Tests : journée personnalisée (0.46.0). Le choix « Journée personnalisée » permet de saisir la cible de présence nette du jour (ex. 06:00 un jour de formation).
Lancer depuis la racine du dépôt :  PYTHONDONTWRITEBYTECODE=1 python3 tests/test_journee_personnalisee.py
Aucune donnée réelle.
"""
import sys
from datetime import datetime

from playwright.sync_api import sync_playwright

from test_calendrier import RESULTS, URL, check, seed_defaults

MARDI = datetime(2026, 11, 3)
SAMEDI = '2026-11-07'


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        pg = browser.new_page(viewport={'width': 390, 'height': 700})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.install(time=MARDI.replace(hour=9))
        pg.goto(URL)
        seed_defaults(pg)
        print('Journée personnalisée (0.46.0)')
        rap = "(d) => PDJ.workReport(d, PDJ.defaultSettings(), '2026-11-03', '2026-11-03', '2026-11-03', null).days[0]"
        base = pg.evaluate("() => (%s)({})" % rap)
        cust = pg.evaluate("() => (%s)({'2026-11-03': Object.assign(PDJ.emptyDay(), {target: 360})})" % rap)
        both = pg.evaluate("() => (%s)({'2026-11-03': Object.assign(PDJ.emptyDay(), {target: 360, half: true})})" % rap)
        check('la cible personnalisée remplace la cible habituelle', cust['target'] == 360 and base['target'] > 360, (base, cust))
        check('la cible personnalisée prime sur la demi-journée', both['target'] == 360 and both['custom'] is True, both)
        bad = pg.evaluate("() => (%s)({'2026-11-03': Object.assign(PDJ.emptyDay(), {target: 0})})" % rap)
        check('une cible nulle est ignorée', bad['target'] == base['target'], bad)
        pg.click('[data-day-nav=today]')
        check('le choix « Journée personnalisée » est proposé', pg.locator('#day-half option[value=custom]').count() == 1)
        check('pas de champ cible tant que le choix n’est pas fait', pg.locator('#day-target').count() == 0)
        pg.select_option('#day-half', 'custom')
        check('le champ cible apparaît, prérempli avec la cible habituelle', pg.locator('#day-target').count() == 1 and pg.input_value('#day-target') == '%02d:%02d' % divmod(base['target'], 60), pg.input_value('#day-target'))
        pg.fill('#day-target', '6:00')
        pg.locator('#day-target').blur()
        check('la barre affiche 6 h', '6 h' in pg.inner_text('.workbar') or '06:00' in pg.inner_text('.workbar') or '6h' in pg.inner_text('.workbar').replace(' ', ''), pg.inner_text('.workbar'))
        pg.reload()
        check('le choix et la valeur sont conservés après rechargement', pg.eval_on_selector('#day-half', 'e => e.value') == 'custom' and pg.input_value('#day-target') == '06:00')
        pg.fill('#day-target', 'abc')
        pg.locator('#day-target').blur()
        check('une saisie invalide garde la valeur précédente', pg.input_value('#day-target') == '06:00', pg.input_value('#day-target'))
        pg.select_option('#day-half', 'half')
        check('le passage en demi-journée retire la cible personnalisée', pg.locator('#day-target').count() == 0 and pg.eval_on_selector('#day-half', 'e => e.value') == 'half')
        pg.select_option('#day-half', 'full')
        check('retour à la journée entière', pg.eval_on_selector('#day-half', 'e => e.value') == 'full' and pg.locator('#day-target').count() == 0)
        wk = pg.evaluate("() => PDJ.workReport({'%s': Object.assign(PDJ.emptyDay(), {target: 360})}, PDJ.defaultSettings(), '%s', '%s', '%s', null).days[0].target" % (SAMEDI, SAMEDI, SAMEDI, SAMEDI))
        check('un week-end reste sans cible', wk == 0, wk)
        check('aucune erreur JavaScript', not errs, errs)
        browser.close()
    bad = [n for n, ok in RESULTS if not ok]
    print('\n%d vérifications, %d échec(s)' % (len(RESULTS), len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
