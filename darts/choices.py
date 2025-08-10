from django.db import models

from django.utils.translation import gettext_lazy as _

class ArrowChoices(models.TextChoices):
    S1 = "S1", _("Single 1")
    D1 = "D1", _("Double 1")
    T1 = "T1", _("Triple 1")

    S2 = "S2", _("Single 2")
    D2 = "D2", _("Double 2")
    T2 = "T2", _("Triple 2")

    S3 = "S3", _("Single 3")
    D3 = "D3", _("Double 3")
    T3 = "T3", _("Triple 3")

    S4 = "S4", _("Single 4")
    D4 = "D4", _("Double 4")
    T4 = "T4", _("Triple 4")

    S5 = "S5", _("Single 5")
    D5 = "D5", _("Double 5")
    T5 = "T5", _("Triple 5")

    S6 = "S6", _("Single 6")
    D6 = "D6", _("Double 6")
    T6 = "T6", _("Triple 6")

    S7 = "S7", _("Single 7")
    D7 = "D7", _("Double 7")
    T7 = "T7", _("Triple 7")

    S8 = "S8", _("Single 8")
    D8 = "D8", _("Double 8")
    T8 = "T8", _("Triple 8")

    S9 = "S9", _("Single 9")
    D9 = "D9", _("Double 9")
    T9 = "T9", _("Triple 9")

    S10 = "S10", _("Single 10")
    D10 = "D10", _("Double 10")
    T10 = "T10", _("Triple 10")

    S11 = "S11", _("Single 11")
    D11 = "D11", _("Double 11")
    T11 = "T11", _("Triple 11")

    S12 = "S12", _("Single 12")
    D12 = "D12", _("Double 12")
    T12 = "T12", _("Triple 12")

    S13 = "S13", _("Single 13")
    D13 = "D13", _("Double 13")
    T13 = "T13", _("Triple 13")

    S14 = "S14", _("Single 14")
    D14 = "D14", _("Double 14")
    T14 = "T14", _("Triple 14")

    S15 = "S15", _("Single 15")
    D15 = "D15", _("Double 15")
    T15 = "T15", _("Triple 15")

    S16 = "S16", _("Single 16")
    D16 = "D16", _("Double 16")
    T16 = "T16", _("Triple 16")

    S17 = "S17", _("Single 17")
    D17 = "D17", _("Double 17")
    T17 = "T17", _("Triple 17")

    S18 = "S18", _("Single 18")
    D18 = "D18", _("Double 18")
    T18 = "T18", _("Triple 18")

    S19 = "S19", _("Single 19")
    D19 = "D19", _("Double 19")
    T19 = "T19", _("Triple 19")

    S20 = "S20", _("Single 20")
    D20 = "D20", _("Double 20")
    T20 = "T20", _("Triple 20")

    SB = "SB", _("Single Bull")
    B = "B", _("Bull")

    NS = "NS", _("No Score")
    EMPTY = "", _("")

class MatchTypeChoices(models.IntegerChoices):
    T_501 = 1, _("Standard 501")
    T_301 = 2, _("Standard 301")
    T_CRICKET = 3, _("Cricket")