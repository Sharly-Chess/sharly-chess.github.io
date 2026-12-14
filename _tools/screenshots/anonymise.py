"""Replaces the people of a screenshot data folder with made-up ones, so that
no real player, arbiter or organiser appears in the documentation.

The example events of the application are copies of real tournaments, and the
FFE and FIDE databases list real players. In every event of the data folder and
in both databases, each person gets a made-up name, FIDE ID, FFE licence and
date of birth (the year is kept), and each club a made-up name. The same person
gets the same made-up identity everywhere, so that the imports and the rating
checks still find the players in the databases. Ratings, titles, federations,
genders and results are kept. Emails and phone numbers are replaced, comments
and journals emptied.

Run it once, on a fresh data folder, with the application stopped.

Usage: anonymise.py DATA_FOLDER"""
import hashlib, json, sqlite3, sys, unicodedata
from pathlib import Path

FIRST = {
    'fr': (
        'Antoine Arthur Baptiste Benoît Bruno Cédric Clément Damien Denis Didier Émile Étienne Fabien '
        'Florian Gaël Gilles Guillaume Henri Hugo Jacques Jérôme Julien Laurent Léo Loïc Louis Lucas '
        'Marc Mathis Maxime Nathan Nicolas Olivier Pascal Paul Pierre Quentin Raphaël Rémi Romain '
        'Samuel Sébastien Simon Théo Thibault Thomas Tristan Valentin Victor Yann Yves',
        'Adèle Agathe Alice Amélie Anaïs Anne Audrey Camille Capucine Chloé Claire Clara Élise Emma '
        'Éva Fanny Florence Gaëlle Hélène Inès Jade Jeanne Julie Juliette Laura Léa Lina Louise Lucie '
        'Manon Margaux Marie Marine Mathilde Maëlle Nadia Noémie Océane Pauline Rose Salomé Sarah '
        'Sophie Valérie Zoé'),
    'de': ('Andreas Bernd Christian Felix Florian Jan Jonas Klaus Lukas Markus Matthias Niklas Stefan Tobias Uwe',
           'Anna Birgit Claudia Elisabeth Franziska Hanna Julia Katrin Lena Maria Sabine Sandra Ulrike'),
    'es': ('Alejandro Andrés Carlos Diego Javier Jorge Luis Manuel Miguel Pablo Sergio',
           'Ana Carmen Elena Isabel Laura Lucía Marta Paula Sofía'),
    'en': ('Adam Ben Daniel David Edward George Harry James Jack Michael Oliver Peter Samuel Thomas William',
           'Alice Amy Charlotte Emily Grace Hannah Jessica Lucy Olivia Rachel Sophie'),
    'it': ('Alessandro Andrea Davide Francesco Giovanni Lorenzo Luca Marco Matteo Paolo',
           'Chiara Elena Francesca Giulia Laura Martina Sara Valentina'),
    'in': ('Aarav Aditya Arjun Karthik Nikhil Pranav Rahul Rohan Siddharth Vikram',
           'Ananya Divya Isha Kavya Meera Neha Priya Riya Sneha'),
    'ru': ('Alexei Andrei Dmitri Igor Ivan Mikhail Nikolai Pavel Sergei Vladimir',
           'Anna Daria Ekaterina Irina Natalia Olga Svetlana Tatiana'),
}
LAST = {
    'fr': (
        'ARNAUD AUBERT BARBIER BARON BERNIER BESNARD BLANCHARD BOUCHER BRUNET CARON CARRÉ CHARPENTIER '
        'CHEVALIER CLÉMENT COLIN COLLET DANIEL DESCHAMPS DUBOIS DUMAS DUPUIS FABRE FAURE FLEURY GAILLARD '
        'GARNIER GAUTHIER GÉRARD GILLET GIRAUD GUÉRIN GUILLOT HAMON HUET JACOB JOLY LACROIX LAMBERT '
        'LE_GALL LE_ROUX LEBLANC LECLERC LEFEBVRE LEGRAND LEMAIRE LEMOINE LUCAS MALLET MARCHAL MARIE '
        'MEUNIER MICHAUD MOREL MOULIN NOËL OLIVIER PERRIN PICARD POIRIER RENAUD REY RIVIÈRE ROCHE '
        'ROLLAND ROUSSEL ROY SCHMITT TESSIER VASSEUR VIDAL ALLARD ANDRÉ BAILLY BENARD BERTIN BOULANGER '
        'BOURGEOIS BRETON BRIAND CAMUS CHAUVIN COUSIN DELMAS DEVAUX DROUET DUFOUR DUPRÉ FERRAND FOUCHER '
        'FOURNIER GAUDIN GERMAIN GODARD GRENIER GUICHARD HÉBERT HUMBERT JOUBERT LANGLOIS LAURENT LEBRUN '
        'LECOMTE LEDUC LEROY LESAGE MAILLARD MARCHAND MARTEL MENARD MERCIER MILLET MONNIER NICOLAS '
        'PAQUET PASQUIER PELLETIER PERROT PHILIPPE POULAIN PRÉVOST RENARD RICHARD RIGAUD ROBIN ROGER '
        'SAUVAGE TANGUY THIBAULT TISSIER VALLÉE VERDIER VINCENT'),
    'de': 'BAUER BECKER FISCHER HARTMANN HOFFMANN KELLER KRÜGER LANGE MEYER RICHTER SCHÄFER SCHULZ WAGNER WEBER',
    'es': 'CASTRO DÍAZ FERNÁNDEZ GARCÍA GÓMEZ LÓPEZ MARTÍNEZ MORENO NAVARRO ORTIZ RAMOS RUIZ SÁNCHEZ TORRES',
    'en': 'BAKER BROWN CARTER CLARKE EVANS HUGHES JOHNSON MORGAN PARKER ROBERTS TAYLOR TURNER WALKER WRIGHT',
    'it': 'BIANCHI COLOMBO CONTI ESPOSITO FERRARI GALLO MARINO RICCI ROMANO RUSSO',
    'in': 'IYER KUMAR MENON NAIR PATEL RAO REDDY SHARMA SINGH VERMA',
    'ru': 'IVANOV KOZLOV MOROZOV NOVIKOV ORLOV PETROV POPOV SOKOLOV VOLKOV',
}
FEDERATIONS = {
    'de': 'GER AUT SUI LIE',
    'es': 'ESP ARG MEX COL CHI PER VEN CUB URU',
    'en': 'ENG USA IRL SCO WLS CAN AUS NZL',
    'it': 'ITA SMR',
    'in': 'IND SRI BAN',
    'ru': 'RUS UKR BLR KAZ GEO ARM AZE UZB',
}
GROUP = {fed: group for group, feds in FEDERATIONS.items() for fed in feds.split()}
CLUB_KINDS = ["Échiquier", "Cercle d'échecs", "Club d'échecs", 'Les Cavaliers', 'La Tour', 'Le Fou du Roi']
CLUB_PLACES = (
    'des Tilleuls|du Val Fleuri|de la Combe|des Hauts-Prés|du Moulin Vert|de la Lande|des Trois Chênes|'
    'du Pré Saint-Jean|de Bellevue|des Coteaux|du Bois Joli|de la Garenne|des Roches|du Grand Pont|'
    'de la Vallée|des Peupliers|du Clos Fleuri|de Beauséjour|des Mésanges|du Petit Bourg|de la Source|'
    'des Grands Champs|du Vieux Port|de Montclair|des Genêts|de la Croix Blanche|du Haut Bois|des Iris|'
    'de Bonne Rive|du Val d\'Ormes').split('|')


def pick(seed, salt, items):
    digest = hashlib.sha256(f'{salt}:{seed}'.encode()).digest()
    return items[int.from_bytes(digest[:8], 'big') % len(items)]


def styled(new, old):
    """Keeps the case of the original: FIDE names are not in capitals."""
    return new if not old or old.isupper() else new.title()


def fake_name(seed, gender, federation, old_last=None, old_first=None):
    group = GROUP.get((federation or '').upper(), 'fr')
    women = str(gender or '').upper() in ('F', 'W')
    first = pick(seed, 'first', FIRST[group][1 if women else 0].split())
    last = pick(seed, 'last', LAST[group].split()).replace('_', ' ')
    return styled(last, old_last), first


def fake_number(n):
    """Another number with as many digits, the same one for the same n, never
    the same for two (an affine permutation of the numbers of that length)."""
    if not n:
        return n
    n = int(n)
    low = 10 ** (len(str(n)) - 1)
    return low + ((n - low) * 7919 + 4242) % (10 * low - low)


def fake_licence(licence):
    """An FFE licence number is a letter and five digits."""
    if not licence or len(licence) < 2 or not licence[1:].isdigit():
        return licence
    digits = licence[1:]
    return licence[0] + str((int(digits) * 7919 + 4242) % 10 ** len(digits)).zfill(len(digits))


def fake_date(seed, date):
    if not date or len(str(date)) < 4:
        return date
    year = str(date)[:4]
    month = pick(seed, 'month', range(1, 13))
    day = pick(seed, 'day', range(1, 29))
    return f'{year}-{month:02}-{day:02}'


def fake_club(club):
    if not club:
        return club
    return f'{pick(club, "kind", CLUB_KINDS)} {pick(club, "place", CLUB_PLACES)}'


def fake_mail(last, first):
    def clean(text):
        text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode().lower()
        return ''.join(c for c in text if c.isalnum() or c == ' ').replace(' ', '-')
    return f'{clean(first)}.{clean(last)}@example.org'


def person_seed(fide_id, licence, last, first, date):
    """What identifies a person in the events and in both databases alike."""
    if fide_id:
        return f'fide:{fide_id}'
    if licence:
        return f'ffe:{licence}'
    return f'name:{last}:{first}:{date}'


def fake_plugin_data(text):
    if not text:
        return text
    try:
        data = json.loads(text)
    except ValueError:
        return text
    ffe = data.get('ffe') if isinstance(data, dict) else None
    if isinstance(ffe, dict):
        if ffe.get('ffe_id'):
            ffe['ffe_id'] = fake_number(ffe['ffe_id'])
        if ffe.get('ffe_licence_number'):
            ffe['ffe_licence_number'] = fake_licence(ffe['ffe_licence_number'])
    sce = data.get('sce') if isinstance(data, dict) else None
    if isinstance(sce, dict):
        for key in ('last_sync_data', 'conflict_sync_data'):
            if sce.get(key) is not None:
                sce[key] = None
    return json.dumps(data, ensure_ascii=False)


def columns(db, table):
    return {row[1] for row in db.execute(f'PRAGMA table_info({table})')}


def anonymise_event(path):
    db = sqlite3.connect(path)
    player_columns = columns(db, 'player')
    rows = db.execute(
        'SELECT id, last_name, first_name, gender, federation, fide_id, national_id, date_of_birth, '
        'club, mail, phone, plugin_data FROM player').fetchall()
    for id_, last, first, gender, federation, fide_id, licence, date, club, mail, phone, plugin_data in rows:
        seed = person_seed(fide_id, licence, last, first, date)
        new_last, new_first = fake_name(seed, gender, federation, last, first)
        db.execute(
            'UPDATE player SET last_name = ?, first_name = ?, fide_id = ?, national_id = ?, '
            'date_of_birth = ?, club = ?, mail = ?, phone = ?, comment = NULL, plugin_data = ? WHERE id = ?',
            (new_last, new_first, fake_number(fide_id), fake_licence(licence), fake_date(seed, date),
             fake_club(club), fake_mail(new_last, new_first) if mail else mail,
             '+33 6 12 34 56 78' if phone else phone, fake_plugin_data(plugin_data), id_))
        if 'year_of_birth' in player_columns and date:
            db.execute('UPDATE player SET year_of_birth = ? WHERE id = ?', (int(str(date)[:4]), id_))
    for id_, last, first, mail, phone, plugin_data in db.execute(
            'SELECT id, last_name, first_name, mail, phone, plugin_data FROM account').fetchall():
        if not (last or first or mail):
            continue
        new_last, new_first = fake_name(f'account:{last}:{first}', None, 'FRA', last, first)
        db.execute('UPDATE account SET last_name = ?, first_name = ?, mail = ?, phone = ?, plugin_data = ? '
                   'WHERE id = ?',
                   (new_last, new_first, fake_mail(new_last, new_first) if mail else mail,
                    '+33 6 12 34 56 78' if phone else phone, fake_plugin_data(plugin_data), id_))
    for name, mail, director in db.execute(
            'SELECT organiser_name, organiser_email, organiser_director FROM info').fetchall():
        if director:
            last, first = fake_name(f'director:{director}', None, 'FRA')
            director = f'{first} {last}'
        db.execute('UPDATE info SET organiser_name = ?, organiser_email = ?, organiser_director = ?',
                   (fake_club(name), 'contact@my-chess-club.org' if mail else mail, director))
    for id_, captain in db.execute("SELECT id, captain_name FROM team WHERE captain_name <> ''").fetchall():
        last, first = fake_name(f'captain:{captain}', None, 'FRA')
        db.execute('UPDATE team SET captain_name = ? WHERE id = ?', (f'{last} {first}', id_))
    db.execute('DELETE FROM journal')
    db.commit()
    db.close()


def anonymise_ffe(path):
    db = sqlite3.connect(path)
    rows = db.execute('SELECT id, ffe_id, last_name, first_name, gender, ffe_licence_number, federation, '
                      'club, fide_id, date_of_birth FROM player').fetchall()
    # The new numbers are those of other players: the unique columns are freed first.
    db.execute("UPDATE player SET ffe_id = -ffe_id, fide_id = -fide_id, "
               "ffe_licence_number = '~' || ffe_licence_number")
    db.executemany(
        'UPDATE player SET ffe_id = ?, last_name = ?, first_name = ?, ffe_licence_number = ?, club = ?, '
        'fide_id = ?, date_of_birth = ? WHERE id = ?',
        [(fake_number(ffe_id), *fake_name(seed, gender, federation, last, first), fake_licence(licence),
          fake_club(club), fake_number(fide_id), fake_date(seed, date), id_)
         for id_, ffe_id, last, first, gender, licence, federation, club, fide_id, date in rows
         for seed in [person_seed(fide_id, licence, last, first, date)]])
    db.commit()
    db.close()


def anonymise_fide(path):
    db = sqlite3.connect(path)
    rows = db.execute('SELECT id, fide_id, last_name, first_name, gender, federation FROM player').fetchall()
    db.execute('UPDATE player SET fide_id = -fide_id')
    db.executemany(
        'UPDATE player SET fide_id = ?, last_name = ?, first_name = ? WHERE id = ?',
        [(fake_number(fide_id), *fake_name(person_seed(fide_id, None, last, first, None), gender, federation,
                                           last, first), id_)
         for id_, fide_id, last, first, gender, federation in rows])
    db.commit()
    db.close()


def main():
    root = Path(sys.argv[1])
    for path in sorted(root.glob('v*/events/*.sce')):
        print('event', path.name)
        anonymise_event(path)
    for path in sorted(root.glob('data_sources/ffe/*.db')):
        print('FFE database', path.name)
        anonymise_ffe(path)
    for path in sorted(root.glob('data_sources/fide/*.db')):
        print('FIDE database', path.name)
        anonymise_fide(path)


if __name__ == '__main__':
    main()
