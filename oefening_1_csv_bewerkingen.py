"""
OEFENING 1: CSV inlezen en bewerkingen uitvoeren (zonder pandas)
=================================================================
Dataset: veldmetingen_gent.csv
Kolommen: punt_id,categorie,zone,x_lambert,y_lambert,hoogte_m,nauwkeurigheid_cm

In deze oefening werk je met de standaardfuncties van Python (geen pandas) om
topografische/GPS-veldmetingen uit een CSV-bestand in te lezen, te filteren,
statistieken te berekenen en een verwerkt CSV-bestand weg te schrijven.

Implementeer onderstaande functies. Verander de functienamen en parameters niet.
Gebruik geen manuele input()-velden: het script moet autonoom kunnen draaien.
"""

import math


def lees_metingen(bestandsnaam):
    """Lees het CSV-bestand in (zonder pandas) en geef een lijst van dictionaries terug.

    Elke dictionary stelt één rij voor met de volgende keys en types:
    - 'punt_id': str
    - 'categorie': str
    - 'zone': str
    - 'x_lambert': float
    - 'y_lambert': float
    - 'hoogte_m': float
    - 'nauwkeurigheid_cm': float

    Parameters:
    - bestandsnaam: pad/naam van het CSV-bestand (str)

    Returns:
    - list[dict]: lijst met alle meetpunten

    Verwachte output (op veldmetingen_gent.csv):
    - Lengte van de lijst: 20
    - Eerste element:
      {'punt_id': 'P001', 'categorie': 'Straatlantaarn', 'zone': 'Centrum',
       'x_lambert': 104820.5, 'y_lambert': 193410.25, 'hoogte_m': 10.45,
       'nauwkeurigheid_cm': 2.1}
    """
    # TODO: Implementeer deze functie
    pass


def filter_op_nauwkeurigheid(metingen, max_nauwkeurigheid_cm):
    """Geef een nieuwe lijst terug met enkel de metingen waarvan
    nauwkeurigheid_cm <= max_nauwkeurigheid_cm.

    Parameters:
    - metingen: lijst van meting-dictionaries
    - max_nauwkeurigheid_cm: maximaal toegelaten nauwkeurigheid in cm (float)

    Returns:
    - list[dict]: gefilterde lijst van metingen

    Verwachte output (met max_nauwkeurigheid_cm = 3.0):
    - Lengte: 12
    - ID's: ['P001', 'P003', 'P005', 'P006', 'P008', 'P009',
             'P011', 'P013', 'P014', 'P016', 'P017', 'P019']
    """
    # TODO: Implementeer deze functie
    pass


def tel_per_categorie(metingen):
    """Maak een frequentietabel die per categorie telt hoeveel metingen er zijn.

    Parameters:
    - metingen: lijst van meting-dictionaries

    Returns:
    - dict[str, int]: {categorie: aantal}

    Verwachte output:
    - Op alle metingen (20):
      {'Straatlantaarn': 4, 'Boom': 5, 'Putdeksel': 4, 'Bank': 3, 'Meetpunt': 4}
    - Op gefilterde metingen (<= 3.0 cm, 12):
      {'Straatlantaarn': 4, 'Putdeksel': 4, 'Meetpunt': 4}
    """
    # TODO: Implementeer deze functie
    pass


def gemiddelde_hoogte_per_zone(metingen):
    """Bereken per zone de gemiddelde hoogte_m, afgerond op 2 decimalen.

    Parameters:
    - metingen: lijst van meting-dictionaries

    Returns:
    - dict[str, float]: {zone: gemiddelde_hoogte}

    Verwachte output (op alle 20 metingen):
    - {'Centrum': 10.4, 'Zuid': 11.23, 'Noord': 9.87, 'Oost': 12.2}
    """
    # TODO: Implementeer deze functie
    pass


def bereken_zwaartepunt(metingen):
    """Bereken de gemiddelde (x_lambert, y_lambert)-coördinaat van de metingen.

    Parameters:
    - metingen: lijst van meting-dictionaries

    Returns:
    - tuple[float, float]: (gem_x, gem_y), elk afgerond op 2 decimalen.
      Als de lijst leeg is, geef (0.0, 0.0) terug.

    Verwachte output:
    - Op alle 20 metingen: (104939.08, 193411.04)
    - Op een lege lijst []: (0.0, 0.0)
    """
    # TODO: Implementeer deze functie
    pass


def bereken_afstand_tot_punt(meting, ref_x, ref_y):
    """Bereken de Euclidische afstand (in meter) tussen één meting en een
    referentiepunt (ref_x, ref_y), afgerond op 2 decimalen.

    Formule: sqrt((x - ref_x)^2 + (y - ref_y)^2)

    Parameters:
    - meting: dictionary met minstens 'x_lambert' en 'y_lambert'
    - ref_x: x-coördinaat van het referentiepunt (float)
    - ref_y: y-coördinaat van het referentiepunt (float)

    Returns:
    - float: afstand in meter (afgerond op 2 decimalen)

    Verwachte output (met ref_x = 104900.0, ref_y = 193400.0):
    - Voor P001: 80.16
    - Voor P020: 276.53
    """
    # TODO: Implementeer deze functie
    pass


def schrijf_gefilterd_csv(metingen, ref_x, ref_y, uitvoerbestand):
    """Schrijf de opgegeven metingen weg naar een nieuw CSV-bestand (UTF-8,
    komma als scheidingsteken) met een extra kolom 'afstand_tot_ref_m'.

    Header van het nieuwe bestand:
    punt_id,categorie,zone,x_lambert,y_lambert,hoogte_m,nauwkeurigheid_cm,afstand_tot_ref_m

    Parameters:
    - metingen: lijst van meting-dictionaries
    - ref_x: x-coördinaat van het referentiepunt (float)
    - ref_y: y-coördinaat van het referentiepunt (float)
    - uitvoerbestand: naam van het aan te maken CSV-bestand (str)

    Returns:
    - int: aantal weggeschreven datarijen (zonder header)

    Verwachte output (met gefilterde metingen <= 3.0 cm):
    - Returnwaarde: 12
    - Bestand 'veldmetingen_verwerkt.csv' bevat 1 headerlijn + 12 datarijen
    - Eerste datarij:
      P001,Straatlantaarn,Centrum,104820.5,193410.25,10.45,2.1,80.16
    """
    # TODO: Implementeer deze functie
    pass


if __name__ == "__main__":
    bestand = "veldmetingen_gent.csv"
    ref_x, ref_y = 104900.0, 193400.0

    print("=== 1. Inlezen ===")
    metingen = lees_metingen(bestand)
    print(f"Aantal metingen: {len(metingen) if metingen else None}")
    print(f"Eerste meting: {metingen[0] if metingen else None}")

    print("\n=== 2. Filteren (nauwkeurigheid <= 3.0 cm) ===")
    gefilterd = filter_op_nauwkeurigheid(metingen, 3.0)
    if gefilterd:
        print(f"Aantal over: {len(gefilterd)}")
        print(f"ID's: {[m['punt_id'] for m in gefilterd]}")

    print("\n=== 3. Tellen per categorie ===")
    print("Alle metingen:", tel_per_categorie(metingen))
    print("Gefilterde metingen:", tel_per_categorie(gefilterd))

    print("\n=== 4. Gemiddelde hoogte per zone ===")
    print(gemiddelde_hoogte_per_zone(metingen))

    print("\n=== 5. Zwaartepunt ===")
    print("Alle metingen:", bereken_zwaartepunt(metingen))
    print("Lege lijst:", bereken_zwaartepunt([]))

    print("\n=== 6. Afstand tot referentiepunt ===")
    if metingen:
        print("P001:", bereken_afstand_tot_punt(metingen[0], ref_x, ref_y))
        print("P020:", bereken_afstand_tot_punt(metingen[-1], ref_x, ref_y))

    print("\n=== 7. Wegschrijven naar CSV ===")
    aantal = schrijf_gefilterd_csv(gefilterd, ref_x, ref_y, "veldmetingen_verwerkt.csv")
    print(f"Aantal weggeschreven rijen: {aantal}")
