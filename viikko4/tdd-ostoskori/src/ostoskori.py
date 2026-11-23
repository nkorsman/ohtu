from tuote import Tuote
from ostos import Ostos

class Ostoskori:
    def __init__(self):
        self._tuotteet = []

    def tavaroita_korissa(self):
        return len(self._tuotteet)

    def hinta(self):
        return sum(tuote.hinta() for tuote in self._tuotteet)

    def lisaa_tuote(self, lisattava: Tuote):
        self._tuotteet.append(lisattava)

    def poista_tuote(self, poistettava: Tuote):
        self._tuotteet.remove(poistettava)

    def tyhjenna(self):
        self._tuotteet = []

    def ostokset(self):
        ostokset = {}
        for tuote in self._tuotteet:
            if tuote in ostokset:
                ostokset[tuote].muuta_lukumaaraa(1)
            else:
                ostokset[tuote] = Ostos(tuote)
        return list(ostokset.values())
