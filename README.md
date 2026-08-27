# crimes
This project analyzes the number and types of crimes committed in Chicago from 2001 to 2016. It was completed as part of a university course assignment.

# Analýza kriminality (Crimes_2001_to_present_sample.csv)

## Popis projektu

Tento projekt je průzkumná analýza dat o trestné činnosti na základě datové sady Crimes_2001_to_present_sample.csv. Skript pomocí knihoven pandas, numpy, matplotlib a seaborn zpracovává data a vytváří grafy popisující strukturu a časové rozložení kriminality. Kód je rozdělený do funkcí a třídy CrimeAnalyzer a je pokrytý automatickými testy.

## Co skript dělá

1. Načtení a příprava dat
   Třída CrimeAnalyzer načte CSV soubor a převede sloupec Date na datový typ datetime
   Odvodí nové sloupce: Hour, DayOfWeek, Month, Year

2. Distribuce typů trestných činů
    Sloupcový graf 15 nejčastějších typů trestných činů (Primary Type)

3. Nejčastější místa činu
   Top 10 hodnot sloupce Location Description vyjádřených v procentech z celkového počtu záznamů

4. Časové rozložení kriminality
   Podle hodiny dne (0–23)
   Podle dne v týdnu (pondělí–neděle)
   Podle měsíce (leden–prosinec)
   Podle roku (2001-2016)

5. Analýza den vs. noc
   Přepočet počtu trestných činů na míru viktimizace vzhledem k odhadované aktivní populaci ve dne a v noci
   Stejná analýza je následně provedena zvlášť pro každý typ trestného činu

## Struktura kódu
Funkce (get_day_hours, get_night_hours, compute_active_population, to_percentage, victimization_rate, day_night_split) počítají hodnoty potřebné pro analýzu a mají typové anotace a docstringy
Třída CrimeAnalyzer zapouzdřuje načtení dat (load_data) a metody pro vykreslení jednotlivých grafů (plot_hourly_distribution, plot_day_vs_night a další).
Metoda run_all spustí celou analýzu od načtení dat po vykreslení všech grafů.

## Jak spustit

1. Nainstalujte závislosti:

pip install -r requirements.txt


2. Upravte cestu k datovému souboru v proměnné file_path uvnitř skriptu crime.py, aby odpovídala umístění souboru Crimes_2001_to_present_sample.csv na vašem počítači.

3. Spusťte skript:


python crime.py


Skript postupně zobrazí jednotlivé grafy, každý v samostatném okně.

## Automatické testy

Projekt obsahuje soubor test_crime.py s automatickými testy pro funkce a třídu CrimeAnalyzer.

Spuštění testů:

python -m unittest test_crime.py

## Výsledky a závěr analýzy den vs. noc

Po spuštění analýzy zvlášť pro každý typ trestného činu se ukázal jasný vzorec:

**Vyšší míra v noci** (v některých případech i několikanásobně oproti dni): Homicide, Crim Sexual Assault, Arson, Liquor Law Violation, Interference with Public Officer, Stalking, Domestic Violence, Sex Offense. Jde převážně o násilné a mezilidské trestné činy, které se soustředí do nočních hodin – i přes menší aktivní populaci v noci je míra viktimizace u těchto kategorií výrazně vyšší než ve dne.

**Vyšší míra ve dne**: Kidnapping, Obscenity, Intimidation, Gambling, Non-Criminal, Other Narcotic Violation. Tyto kategorie jsou pravděpodobně spojené s denní aktivitou a kontrolní/hlídkovou činností (např. odhalování nelegálních sázek nebo drogových deliktů se často děje během denních hodin).

**Přibližně vyrovnané**: Public Peace Violation, Offense Involving Children – u těchto typů se den a noc výrazně neliší.


**Míra viktimizace v noci je vyšší téměř u všech četných kategorií** (Battery 0,653 % vs. 0,358 %, Criminal Damage 0,450 % vs. 0,211 %, Motor Vehicle Theft 0,174 % vs. 0,088 %, Robbery 0,155 % vs. 0,065 %, Prostitution 0,047 % vs. 0,017 %, Narcotics, Weapons Violation). Celkový souhrnný graf potvrzuje totéž: 3,04 % v noci vs. 2,13 % ve dne. Důvod je kombinace několika faktorů, ne jen nižší počet lidí venku v noci:
- Nižší přirozený dohled – potmě je méně svědků a méně lidí, kteří by incident zaznamenali nebo zasáhli, což u vloupání, krádeží aut a poškození majetku pachatelům nahrává.
- Menší bdělost obětí – v noci jsou lidé častěji unavení, pod vlivem alkoholu nebo méně opatrní, což zvyšuje riziko loupeže či napadení.
- Koncentrace nočního života – bary, noční podniky a s tím spojené konflikty (Battery, Assault, Weapons Violation) se logicky odehrávají převážně večer a v noci.
- Naopak u kategorií jako Deceptive Practice (podvody) je vyšší podíl ve dne, protože jde často o telefonické/úřední podvody a jejich nahlášení probíhá během pracovní doby.

**Rozložení podle hodiny dne** má dvě špičky: kolem půlnoci (hodina 0) a podvečer/večer (17–20 h), zatímco nejnižší je brzy ráno (3–6 h). Večerní špička odpovídá vyšší sociální aktivitě (konec pracovní doby, večerní program, noční život). Neobvykle vysoký podíl přesně v hodině 0 je zčásti datový artefakt – v mnoha policejních systémech se jako čas incidentu zapisuje půlnoc (00:00), pokud přesný čas není znám, takže se do tohoto "koše" nahromadí i případy, kde skutečná hodina nebyla zaznamenána.

**Rozložení podle měsíce** ukazuje nejvyšší podíl v létě (červen–srpen) a nejnižší v únoru. To zčásti odráží skutečnou sezónnost (teplejší počasí → více lidí venku → více příležitostí ke kriminalitě, zejména majetkové a pouliční), ale částečně jde i o čistě kalendářní efekt: únor má jen 28 (výjimečně 29) dní oproti 30–31 dnům u ostatních měsíců, takže i při stejné denní míře kriminality vyjde jeho celkový podíl z celého roku o něco nižší. Pro přesné srovnání měsíců by bylo vhodnější počítat průměrný počet zločinů na den v měsíci, ne celkový součet za měsíc.

**Rozložení podle dne v týdnu** má nejvyšší podíl v pátek a nejnižší v neděli (v neděli je nejvíc rodinného a nejméně sociálního "venkovního" programu), což je konzistentní s tím, že pátek je začátek víkendu a nejvíce spojen s večerním/nočním společenským životem.

**Nejčastější místa**  potvrzují totéž zaměření na veřejný prostor: STREET a SIDEWALK dohromady tvoří velkou část záznamů, spolu s RESIDENCE a APARTMENT – tedy kombinace pouličních trestných činů a majetkových deliktů v místě bydliště.

**Celkový trend v čase** (graf Crime Trends Over Years) ukazuje dlouhodobý pokles počtu trestných činů od začátku 2000 let do současnosti, s výrazným propadem na konci sledovaného období – to může odrážet skutečný pokles kriminality, ale u vzorkovaných dat i to, že poslední rok/roky nejsou v datové sadě kompletní (např. obsahují jen několik měsíců).

## Použití AI nástrojů

Při práci na projektu jsem použila ChatGPT jako pomoc při učení se pandas a seaborn, při vymýšlení logiky pro rozdělení záznamů na denní a noční hodiny

## Požadavky

Python 3.8+, viz requirements.txt
