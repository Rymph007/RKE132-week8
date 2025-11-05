import random


def calculate_hit(name, weapon):
    baas=len(name)
    boonus=random.randint(0,len(weapon))

    return baas+boonus

'''
Arvutab löögijõu vastavalt kangelase nime pikkusele ja relva nime pikkusele.

Lõõgijõud = kangelase nime pikkus + juhuslik arv vahemikus 0 kuni relva pikkus.

Args:
hero_name (str): Tegelase nimi.

Returns:
int: lõõgijõu arvuline väärtus
'''