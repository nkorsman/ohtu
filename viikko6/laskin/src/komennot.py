class KomentoTehdas:
    _historia = []

    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote

    def _syote(self):
        return int(self._lue_syote())

    def suorita(self):
        self._historia.append(self._sovelluslogiikka.arvo())
        self._laske()

    def _laske(self):
        raise NotImplementedError


class Summa(KomentoTehdas):
    def _laske(self):
        self._sovelluslogiikka.plus(self._syote())


class Erotus(KomentoTehdas):
    def _laske(self):
        self._sovelluslogiikka.miinus(self._syote())


class Nollaus(KomentoTehdas):
    def _laske(self):
        self._sovelluslogiikka.nollaa()


class Kumoa(KomentoTehdas):
    def suorita(self):
        if self._historia:
            self._sovelluslogiikka.aseta_arvo(self._historia.pop())
