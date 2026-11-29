# ====== KONFIGURACJA ======
KANAL = 67                     # radio.setGroup(67) - wg wytycznych
LICZBA_RUND = 5                # ile rund sklada sie na gre

radio.set_group(KANAL)

# ====== POMOCNICZE ======
def zpad(id_liczba):
    # id jako TEKST, np. 7 -> "007"
    tekst = convert_to_text(id_liczba)
    while len(tekst) < 3:
        tekst = "0" + tekst
    return tekst

def czekaj_na_puszczenie():
    # czekamy, az gracz pusci przycisk (zeby klikniecie nie liczilo sie podwojnie)
    while input.button_is_pressed(Button.A) or input.button_is_pressed(Button.B):
        basic.pause(20)

def graj_runde():
    # Losowe oczekiwanie, potem CEL - trzeba szybko nacisnac A lub B
    basic.show_icon(IconNames.ASLEEP)
    basic.pause(Math.random_range(1500, 4000))
    basic.show_icon(IconNames.TARGET)
    start = input.running_time()
    while True:
        if input.button_is_pressed(Button.A) or input.button_is_pressed(Button.B):
            czas = input.running_time() - start
            punkty = 500 - czas // 2       # max 500 pkt za runde
            if punkty < 1:
                punkty = 1
            basic.show_icon(IconNames.HAPPY)
            czekaj_na_puszczenie()
            return punkty
        if input.running_time() - start > 1500:
            basic.show_icon(IconNames.SAD)  # za wolno - 0 punktow
            czekaj_na_puszczenie()
            return 0

# ====== GRA (start przyciskiem A) ======
def on_button_a():
    id_gry = zpad(Math.random_range(1, 1000))   # id jako tekst, np. "007"
    wynik = 0
    basic.show_string("START!")
    for i in range(LICZBA_RUND):
        basic.clear_screen()
        basic.pause(800)
        wynik = wynik + graj_runde()
        basic.show_number(wynik)                # wynik czesciowy
    # ---- KONIEC GRY: JEDNA WYSYLKA ----
    basic.show_string("Koniec")
    wiadomosc = id_gry + "|" + convert_to_text(wynik)
    # sprawdzenie limitu 19 znakow przed wyslaniem
    if len(wiadomosc) <= 19:
        radio.send_string(wiadomosc)
        basic.show_string(wiadomosc)            # pokaz wyslana wiadomosc
        basic.show_icon(IconNames.YES)
    else:
        basic.show_string("ZA DLUGIE")
    basic.pause(1000)
    basic.clear_screen()

input.on_button_pressed(Button.A, on_button_a)
