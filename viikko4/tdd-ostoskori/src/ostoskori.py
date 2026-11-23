from tuote import Tuote

class Ostoskori:
    def __init__(self):
        self._tuotteet = []

    def tavaroita_korissa(self):
        return len(self._tuotteet)

    def hinta(self):
        return 0

    def lisaa_tuote(self, lisattava: Tuote):
        self._tuotteet.append(lisattava)

    def poista_tuote(self, poistettava: Tuote):
        pass

    def tyhjenna(self):
        pass

    def ostokset(self):
        pass
