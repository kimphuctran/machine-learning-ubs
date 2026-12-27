# Machine learning met Python

Tussen 2014 en 2018, vóór zijn aanstelling bij ENSAIT, redigeerde en voltooide Kim Phuc Tran zijn verzameling lesmateriaal. Binnen die periode ontwikkelde en doceerde hij *Python et machine learning* in **2017–2018** aan de Université Bretagne Sud. Het vak omvatte 24 uur werkcollege voor studenten in het derde bachelorjaar (Licence 3). In december 2026 verzorgde hij de eindredactie, werkte hij enkele voorbeelden en Pythonpractica bij op basis van de actuele kennis en maakte hij het materiaal openbaar. [Geschiedenis van het vak](../HISTORY.md)

Kim Phuc Tran gaf van december 2017 tot en met augustus 2018 les aan de UBS. Deze werkcolleges bouwden voort op het onderwijs dat hij sinds 2009 ontwikkelde, te beginnen met wiskunde voor ingenieurs en regeltechniek in Vietnam. In september 2018 trad hij in dienst bij ENSAIT. [Onderwijsoverzicht, §1.2.1 (PDF)](https://hal.science/tel-05637341v1/document#page=23)

Begin met de [inleiding tot Python](../lectures/00-python.md). Bereken de voorspelde dikte van het vierde monster en vergelijk die met de uitvoer van het [eerste Pythonprogramma](../labs/00_python.py). De [Engelstalige cursus](https://cdn.jsdelivr.net/gh/kimphuctran/machine-learning-ubs@382225f52e386709d85d390bf407e257af7ce635/edition/Machine_Learning_UBS.pdf) bevat uitgewerkte voorbeelden en oplossingen. De [Franstalige dia’s](https://cdn.jsdelivr.net/gh/kimphuctran/machine-learning-ubs@382225f52e386709d85d390bf407e257af7ce635/slides/Diaporama_FR.pdf) zijn bedoeld voor het werkcollege.

[Download de Engelstalige cursus (pdf)](https://github.com/kimphuctran/machine-learning-ubs/raw/382225f52e386709d85d390bf407e257af7ce635/edition/Machine_Learning_UBS.pdf) · [Download de Franstalige dia’s (pdf)](https://github.com/kimphuctran/machine-learning-ubs/raw/382225f52e386709d85d390bf407e257af7ce635/slides/Diaporama_FR.pdf)

| Practicum | Onderzoeksvraag |
|---|---|
| [Ridge-regressie](../labs/01_regression.py) | Hoe stabiel zijn coëfficiënten wanneer sensoren sterk samenhangen? |
| [Classificatie](../labs/02_classification.py) | Hoe beoordeel je een model als één klasse minder vaak voorkomt? |
| [Random forest en neuraal netwerk](../labs/03_trees_and_networks.py) | Welk model kies je op basis van validatie om cijfers te herkennen? |
| [PCA en clustering](../labs/04_pca_clustering.py) | Komen de gevonden clusters overeen met de gesimuleerde bedrijfstoestanden? |
| [Project textielinspectie](../capstone/README.md) | Welke rollen moet je inspecteren als een gemist defect acht keer zoveel kost als een vals alarm? |

De [installatie-instructies en lesindeling](../README.md) staan op de startpagina. De [practicumhandleiding](../labs/README.md) geeft opdrachten en referentie-uitkomsten.

## Van monitoring van industriële processen naar beslissingen

Het onderzoek naar meetfouten in kwaliteitsverhoudingen uit 2016 en het windturbineproject in Grenoble in 2016–2017 geven twee concrete vragen: kan een sensorfout op een procesverandering lijken, en waar verschijnt een trillingscomponent als het toerental verandert? De editie van 2026 onderzoekt beide vragen op gesimuleerde gegevens. De HCLM-opdracht laat zien welke eerder juiste inspectiebeslissingen bij een beleidswijziging verloren gaan en welk bewijs nodig is om die wijziging goed te keuren. [Procesmonitoring](../lectures/09-industrial-monitoring.md) · [Trillingscasus](../cases/vibration.md) · [Beslissingsaudit](../lectures/10-governed-updates.md)
