"""
OEFENING 2: Data-analyse met Pandas en grafieken plotten
=========================================================
Dataset: weerstations_vlaanderen.csv
Kolommen: station_id,stad,regio,datum,temperatuur_c,neerslag_mm,wind_kmh,luchtvochtigheid,weersomstandigheid

In deze oefening verwerk je weerdata van 6 Vlaamse meetstations met pandas
en maak je 3 duidelijke grafieken met matplotlib (en/of seaborn) die je
opslaat als PNG-bestand.

Implementeer onderstaande functies. Verander de functienamen en parameters niet.
Gebruik geen manuele input()-velden: het script moet autonoom kunnen draaien.
"""

import pandas as pd
import matplotlib.pyplot as plt


def lees_data(bestandsnaam):
    """Lees het CSV-bestand in met pandas en geef het DataFrame terug.

    Parameters:
    - bestandsnaam: pad/naam van het CSV-bestand (str)

    Returns:
    - pandas.DataFrame

    Verwachte output (op weerstations_vlaanderen.csv):
    - Vorm (shape): (38, 9)
    - Kolommen: ['station_id', 'stad', 'regio', 'datum', 'temperatuur_c',
                 'neerslag_mm', 'wind_kmh', 'luchtvochtigheid', 'weersomstandigheid']
    """
    # TODO: Implementeer deze functie
    pass


def verwijder_duplicaten(df):
    """Verwijder exacte dubbele rijen uit het DataFrame en geef het resultaat terug.

    Parameters:
    - df: pandas.DataFrame

    Returns:
    - pandas.DataFrame zonder dubbele rijen

    Verwachte output:
    - Vorm (shape) vóór opschonen: (38, 9)
    - Vorm (shape) ná opschonen:  (36, 9)   (2 dubbele rijen verwijderd)
    """
    # TODO: Implementeer deze functie
    pass


def voeg_kolommen_toe(df):
    """Voeg twee nieuwe kolommen toe aan (een kopie van) het DataFrame:
    - 'temperatuur_f': (9 / 5) * temperatuur_c + 32   (afgerond op 2 decimalen)
    - 'is_natte_dag': True als neerslag_mm >= 5.0, anders False

    Parameters:
    - df: pandas.DataFrame

    Returns:
    - pandas.DataFrame met de twee nieuwe kolommen

    Verwachte output (na verwijderen duplicaten):
    - Vorm (shape): (36, 11)
    - Rij 0 (Gent, 14.2°C, 0.0 mm):    temperatuur_f = 57.56, is_natte_dag = False
    - Rij 1 (Gent, 12.8°C, 6.4 mm):    temperatuur_f = 55.04, is_natte_dag = True
    - Totaal aantal natte dagen (True): 12
    """
    # TODO: Implementeer deze functie
    pass


def temperatuur_statistieken(df):
    """Bereken basisstatistieken van de kolom 'temperatuur_c' (afgerond op 2 decimalen).

    Parameters:
    - df: pandas.DataFrame met kolom 'temperatuur_c'

    Returns:
    - dict met keys: 'min', 'max', 'gemiddelde', 'std'
      (gebruik df['temperatuur_c'].std() voor de steekproef-standaarddeviatie)

    Verwachte output (op 36 unieke rijen):
    - {'min': 10.8, 'max': 17.5, 'gemiddelde': 13.73, 'std': 1.66}
    """
    # TODO: Implementeer deze functie
    pass


def gemiddelde_per_weersomstandigheid(df):
    """Groepeer op 'weersomstandigheid' en bereken het gemiddelde van
    'temperatuur_c', 'neerslag_mm' en 'wind_kmh', afgerond op 2 decimalen.

    Parameters:
    - df: pandas.DataFrame

    Returns:
    - pandas.DataFrame met index 'weersomstandigheid' en kolommen
      ['temperatuur_c', 'neerslag_mm', 'wind_kmh']

    Verwachte output (op 36 unieke rijen):
                        temperatuur_c  neerslag_mm  wind_kmh
    weersomstandigheid
    Bewolkt                     13.55         1.99     16.91
    Regen                       12.29         7.47     27.26
    Storm                       10.95        14.70     40.00
    Zonnig                      15.58         0.00     11.01
    """
    # TODO: Implementeer deze functie
    pass


def filter_regen_en_wind(df, min_neerslag=5.0, min_wind=20.0):
    """Filter de metingen waarvoor geldt:
    neerslag_mm >= min_neerslag EN wind_kmh >= min_wind.
    Sorteer het resultaat dalend op 'neerslag_mm'.

    Parameters:
    - df: pandas.DataFrame
    - min_neerslag: minimum neerslag in mm (standaard 5.0)
    - min_wind: minimum windsnelheid in km/u (standaard 20.0)

    Returns:
    - pandas.DataFrame gesorteerd dalend op 'neerslag_mm'

    Verwachte output (op 36 unieke rijen, standaardwaarden):
    - Aantal rijen: 12
    - Eerste rij:  WS-003 | Brugge | 2026-10-03 | neerslag_mm = 15.6 | wind_kmh = 42.0
    - Tweede rij:  WS-006 | Kortrijk | 2026-10-03 | neerslag_mm = 13.8 | wind_kmh = 38.0
    - Laatste rij: WS-003 | Brugge | 2026-10-04 | neerslag_mm = 5.2 | wind_kmh = 27.5
    """
    # TODO: Implementeer deze functie
    pass


def plot_gemiddelde_temp_per_stad(df, bestandsnaam="grafiek_temp_per_stad.png"):
    """Maak een staafdiagram (bar plot) van de gemiddelde temperatuur per stad,
    gesorteerd van warmst naar koudst.

    Voorzie:
    - Duidelijke titel, x-label ('Stad') en y-label ('Gemiddelde temperatuur (°C)')
    - Sla de figuur op als `bestandsnaam` en sluit de figuur met plt.close()

    Verwachte output:
    - Bestand 'grafiek_temp_per_stad.png' wordt aangemaakt met 6 staven in volgorde:
      Hasselt (15.12), Leuven (14.63), Antwerpen (14.03),
      Gent (13.32), Kortrijk (12.90), Brugge (12.38)
    """
    # TODO: Implementeer deze functie
    pass


def plot_temp_vs_luchtvochtigheid(df, bestandsnaam="grafiek_temp_vs_vochtigheid.png"):
    """Maak een scatterplot van 'temperatuur_c' (x-as) versus 'luchtvochtigheid' (y-as).
    (Optioneel: kleur de punten in per 'regio' met een legende.)

    Voorzie:
    - Duidelijke titel, x-label ('Temperatuur (°C)') en y-label ('Luchtvochtigheid (%)')
    - Sla de figuur op als `bestandsnaam` en sluit de figuur met plt.close()

    Verwachte output:
    - Bestand 'grafiek_temp_vs_vochtigheid.png' wordt aangemaakt met 36 punten.
    - Je ziet een duidelijke negatieve correlatie: hoe hoger de temperatuur,
      hoe lager de luchtvochtigheid.
    """
    # TODO: Implementeer deze functie
    pass


def plot_temperatuur_per_weer(df, bestandsnaam="grafiek_boxplot_weer.png"):
    """Maak een boxplot van 'temperatuur_c' per 'weersomstandigheid'
    (met matplotlib of seaborn).

    Voorzie:
    - Duidelijke titel, x-label ('Weersomstandigheid') en y-label ('Temperatuur (°C)')
    - Sla de figuur op als `bestandsnaam` en sluit de figuur met plt.close()

    Verwachte output:
    - Bestand 'grafiek_boxplot_weer.png' wordt aangemaakt met 4 boxplots:
      Bewolkt (n=12), Regen (n=10), Storm (n=2), Zonnig (n=12).
    - 'Zonnig' ligt het hoogst (gem. 15.58°C), 'Storm' het laagst (gem. 10.95°C).
    """
    # TODO: Implementeer deze functie
    pass


if __name__ == "__main__":
    bestand = "weerstations_vlaanderen.csv"

    print("=== 1. Data inlezen ===")
    df = lees_data(bestand)
    if df is not None:
        print("Vorm:", df.shape)
        print("Kolommen:", list(df.columns))

    print("\n=== 2. Duplicaten verwijderen ===")
    df = verwijder_duplicaten(df)
    if df is not None:
        print("Vorm na opschonen:", df.shape)

    print("\n=== 3. Nieuwe kolommen toevoegen ===")
    df = voeg_kolommen_toe(df)
    if df is not None:
        print("Vorm:", df.shape)
        print(df[["station_id", "stad", "temperatuur_c", "temperatuur_f", "is_natte_dag"]].head(2))
        print("Aantal natte dagen:", int(df["is_natte_dag"].sum()))

    print("\n=== 4. Temperatuur statistieken ===")
    print(temperatuur_statistieken(df))

    print("\n=== 5. Gemiddelde per weersomstandigheid ===")
    print(gemiddelde_per_weersomstandigheid(df))

    print("\n=== 6. Filter regen en wind ===")
    flt = filter_regen_en_wind(df, min_neerslag=5.0, min_wind=20.0)
    if flt is not None:
        print(f"Aantal rijen: {len(flt)}")
        print(flt[["station_id", "stad", "datum", "neerslag_mm", "wind_kmh"]])

    print("\n=== 7-9. Grafieken aanmaken ===")
    plot_gemiddelde_temp_per_stad(df)
    plot_temp_vs_luchtvochtigheid(df)
    plot_temperatuur_per_weer(df)
    print("Grafieken opgeslagen (indien geïmplementeerd).")
