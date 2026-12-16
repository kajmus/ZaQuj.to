from alembic import op
import sqlalchemy as sa


revision = "9"
down_revision = "8"
branch_labels = None
depends_on = None


questions = sa.table(
    "Pytanie_ABCD",
    sa.column("text", sa.Text),
    sa.column("id_temat", sa.Integer),
    sa.column("correct_answer", sa.Text),
    sa.column("wrong_answer_1", sa.Text),
    sa.column("wrong_answer_2", sa.Text),
    sa.column("wrong_answer_3", sa.Text),
)


QUESTIONS = (
    (
        17,
        "Które przypisanie zadań do warstw modelu OSI jest poprawne?",
        "Sieciowa wyznacza drogę przez węzły, transportowa obsługuje wymianę między procesami.",
        "Transportowa wyznacza drogę przez węzły, sieciowa obsługuje wymianę między procesami.",
        "Łącza danych wyznacza drogę między sieciami, prezentacji nadaje adresy IP.",
        "Fizyczna zarządza sesją, aplikacji przesyła pojedyncze bity przez medium.",
    ),
    (
        17,
        "Jak odróżnić usługę sieciową od protokołu?",
        "Usługa określa, co jest dostępne, protokół reguły komunikacji.",
        "Protokół określa, co jest dostępne, usługa reguły komunikacji.",
        "Usługa jest zawsze sprzętem, protokół wyłącznie programem.",
        "Oba pojęcia oznaczają ten sam fizyczny nośnik transmisji.",
    ),
    (
        18,
        "Jaką możliwość daje kanał full duplex, której nie zapewnia half duplex?",
        "Jednoczesne nadawanie danych w obu kierunkach.",
        "Naprzemienne nadawanie danych w obu kierunkach.",
        "Przesył danych tylko w jednym ustalonym kierunku.",
        "Rezerwację całej trasy między sieciami przed transmisją.",
    ),
    (
        18,
        "Dwa urządzenia komunikują się raz przez skrętkę, raz przez fale radiowe. Co jest potrzebne w obu przypadkach, niezależnie od medium?",
        "Uzgodnione reguły wymiany i interpretacji informacji.",
        "Ten sam typ złącza fizycznego po obu stronach.",
        "Transmisja jednocześnie w obu kierunkach.",
        "Trwale zarezerwowany obwód między urządzeniami.",
    ),
    (
        19,
        "Która cecha jest charakterystyczna dla komutacji pakietów?",
        "Pakiety jednej wiadomości mogą być trasowane niezależnie.",
        "Dla wszystkich pakietów rezerwuje się jedną trasę na cały czas połączenia.",
        "Dane wysyła się dopiero po zestawieniu fizycznego obwodu.",
        "Pakiety muszą dotrzeć do odbiorcy w kolejności nadania.",
    ),
    (
        19,
        "Co zachodzi podczas enkapsulacji danych po stronie nadawczej?",
        "Dane warstwy wyższej umieszcza się w jednostce warstwy niższej.",
        "Dane warstwy niższej usuwa się przed przekazaniem do medium.",
        "Odbiorca wydobywa dane aplikacji jeszcze przed ich nadaniem.",
        "Pakiety zastępuje się trwale zarezerwowanym obwodem.",
    ),
    (
        20,
        "Które stwierdzenie opisuje komutację obwodów?",
        "Kanały są zajęte przez cały czas zestawionego połączenia.",
        "Każdy pakiet wybiera własną trasę bez rezerwacji kanałów.",
        "Trasę ustala się dopiero po zakończeniu przesyłania danych.",
        "Kanały są zwalniane po wysłaniu każdego pakietu osobno.",
    ),
    (
        20,
        "Co odróżnia przełączany obwód wirtualny SVC od stałego PVC?",
        "SVC zestawia się na żądanie, PVC utrzymuje się na stałe.",
        "PVC zestawia się na żądanie, SVC utrzymuje się na stałe.",
        "SVC wymaga osobnego przewodu, PVC jest obwodem logicznym.",
        "SVC służy do szyfrowania, a PVC wyłącznie do kompresji.",
    ),
    (
        21,
        "Po co hostowi adres bramy domyślnej?",
        "Aby przekazywać ruch do sieci spoza sieci lokalnej.",
        "Aby kierować do innych sieci wyłącznie po adresie MAC odbiorcy.",
        "Aby przypisać osobny adres IP każdemu hostowi lokalnemu.",
        "Aby zastąpić tablicę tras we wszystkich routerach.",
    ),
    (
        21,
        "Dlaczego wybór trasy nie musi zależeć wyłącznie od długości drogi do celu?",
        "Znaczenie mogą mieć też obciążenie segmentów i priorytet pakietu.",
        "Najkrótsza droga jest zawsze jednocześnie najmniej obciążona.",
        "Priorytet pakietu określa fizyczną długość każdego łącza.",
        "Tablica tras przechowuje wyłącznie adres nadawcy pakietu.",
    ),
    (
        22,
        "Które rozróżnienie ról IP oraz protokołów transportowych jest poprawne?",
        "IP obsługuje adresowanie i trasowanie, TCP i UDP transport.",
        "TCP i UDP wyznaczają adresy IP, a IP potwierdza dostarczenie danych.",
        "IP steruje wyłącznie aplikacjami, TCP i UDP sygnałem w przewodzie.",
        "IP służy do szyfrowania, TCP i UDP tylko do nazw domenowych.",
    ),
    (
        22,
        "Co odróżnia TCP od UDP w zakresie kontroli dostarczenia danych?",
        "TCP ma mechanizmy kontroli dostarczenia, UDP ich nie zapewnia.",
        "UDP ma mechanizmy kontroli dostarczenia, TCP ich nie zapewnia.",
        "Oba protokoły dają identyczne gwarancje dostarczenia.",
        "Tylko UDP może przesyłać dane między różnymi komputerami.",
    ),
    (
        23,
        "Które przypisanie protokołów do pracy z pocztą elektroniczną jest poprawne?",
        "SMTP przesyła pocztę, IMAP udostępnia skrzynkę na serwerze.",
        "IMAP służy do wysyłania poczty, SMTP do przeglądania folderów.",
        "POP3 służy do wysyłania poczty, SMTP do dostępu do skrzynki.",
        "FTP służy do wysyłania poczty, IMAP do przesyłania plików.",
    ),
    (
        23,
        "Które rozróżnienie najlepiej opisuje FTP i NFS?",
        "FTP służy do przesyłania plików, NFS udostępnia zdalny system plików.",
        "NFS służy do przesyłania plików, FTP udostępnia zdalny system plików.",
        "Oba protokoły służą wyłącznie do obsługi stron internetowych.",
        "Oba protokoły służą wyłącznie do wysyłania wiadomości pocztowych.",
    ),
    (
        24,
        "Co wyróżnia rozproszony atak DDoS na tle ataku DoS prowadzonego z jednego źródła?",
        "Próby przeciążenia usługi pochodzą z wielu źródeł.",
        "Atak dotyczy wyłącznie urządzeń w sieci prywatnej.",
        "Celem jest odczyt danych zamiast ograniczenia dostępności.",
        "Atak nie może prowadzić do niedostępności usługi.",
    ),
    (
        24,
        "Który środek ogranicza odczyt przechwyconej transmisji, ale sam nie usuwa podatności oprogramowania serwera?",
        "Szyfrowanie połączenia, na przykład przy użyciu TLS.",
        "Łatanie podatności w oprogramowaniu serwera.",
        "Monitorowanie natężenia ruchu w sieci.",
        "Skanowanie portów dostępnych na serwerze.",
    ),
    (
        17,
        "Jakie cztery warstwy wyróżnia się w klasycznym modelu referencyjnym TCP/IP (DoD)?",
        "Dostępu do sieci (łącza), internetu (sieciowa), transportowa oraz aplikacji.",
        "Fizyczna, sesji, prezentacji oraz sprzętowa.",
        "Trasowania, szyfrowania, kompresji oraz sprzętu.",
        "Komutacji, adresowania MAC, DNS oraz przeglądarki.",
    ),
    (
        17,
        "Za jakie zadania w modelu OSI odpowiadają warstwy prezentacji oraz sesji (których funkcje w modelu TCP/IP realizuje zwykle warstwa aplikacji)?",
        "Warstwa prezentacji odpowiada za formatowanie, kodowanie i szyfrowanie danych, a warstwa sesji za nawiązywanie, utrzymywanie i zamykanie dialogu między aplikacjami.",
        "Warstwa prezentacji wyznacza trasy pakietów IP, a warstwa sesji kontroluje napięcie w przewodzie.",
        "Warstwa prezentacji przydziela adresy MAC kartom sieciowym, a warstwa sesji zarządza tabelą ARP.",
        "Obie warstwy służą wyłącznie do wykrywania kolizji na współdzielonym kablu koncentrycznym.",
    ),
    (
        17,
        "Czym jest jednostka danych protokołu (PDU – Protocol Data Unit) w komunikacji warstwowej?",
        "Porcją informacji wymienianą między równorzędnymi warstwami na różnych hostach, składającą się z nagłówka (i ewentualnie stopki) danej warstwy oraz danych z warstwy wyższej.",
        "Wyłącznie fizycznym złączem RJ-45 na karcie sieciowej.",
        "Stałym adresem IP przypisanym do routera brzegowego dostawcy.",
        "Programem antywirusowym filtrującym ruch w warstwie fizycznej.",
    ),
    (
        18,
        "Jak działa protokół dostępu do medium CSMA/CA stosowany w sieciach bezprzewodowych Wi-Fi (IEEE 802.11)?",
        "Stacja nasłuchuje medium przed nadaniem i stosuje mechanizmy unikania kolizji (m.in. losowy czas oczekiwania backoff oraz potwierdzenia ACK), ponieważ nie może niezawodnie wykrywać kolizji podczas własnej transmisji.",
        "Stacja wysyła dane bez sprawdzania stanu kanału i przerywa transmisję dopiero po wykryciu zwarcia elektrycznego.",
        "Stacja rezerwuje na stałe osobne pasmo częstotliwości na cały czas działania komputera.",
        "Stacja przesyła dane wyłącznie wtedy, gdy żaden inny router na świecie nie jest włączony.",
    ),
    (
        18,
        "Co różni światłowód jednomodowy od wielomodowego w transmisji optycznej?",
        "Światłowód jednomodowy ma znacznie mniejszą średnicę rdzenia, co ogranicza dyspersję modową i pozwala na transmisję na znacznie większe odległości.",
        "Światłowód wielomodowy przesyła sygnał wyłącznie za pomocą impulsów elektrycznych w miedzianym rdzeniu.",
        "Światłowód jednomodowy nie wymaga źródła światła i działa wyłącznie na falach radiowych.",
        "Światłowód wielomodowy służy wyłącznie do zasilania urządzeń sieciowych (PoE).",
    ),
    (
        18,
        "Na czym polega zwielokrotnianie z podziałem czasu (TDM) we współdzieleniu kanału komunikacyjnego?",
        "Na podziale czasu dostępu do wspólnego medium na cykliczne szczeliny czasowe przydzielane poszczególnym strumieniom danych.",
        "Na przypisaniu każdemu nadajnikowi oddzielnego kabla światłowodowego.",
        "Na jednoczesnym wysyłaniu wszystkich sygnałów na tej samej częstotliwości bez żadnej synchronizacji.",
        "Na szyfrowaniu każdego bajtu innym kluczem publicznym.",
    ),
    (
        19,
        "Jaka jest główna różnica między przełącznikiem (switch) pracującym w warstwie 2 a routerem pracującym w warstwie 3?",
        "Przełącznik przekazuje ramki wewnątrz sieci lokalnej na podstawie adresów MAC, a router kieruje pakiety między różnymi sieciami na podstawie adresów IP.",
        "Przełącznik używa wyłącznie adresów IP, a router wyłącznie adresów MAC kart sieciowych.",
        "Router nie analizuje nagłówków pakietów i rozsyła każdy pakiet na wszystkie swoje porty.",
        "Przełącznik służy wyłącznie do łączenia sieci o różnych protokołach warstwy aplikacji.",
    ),
    (
        19,
        "W jakim celu stosuje się sieci wirtualne VLAN w przełącznikach ethernetowych?",
        "Do logicznego podziału jednej fizycznej infrastruktury przełączników na odizolowane domeny rozgłoszeniowe.",
        "Do zwiększenia fizycznej prędkości transmisji w skrętce miedzianej powyżej prędkości światła.",
        "Do automatycznego przydzielania publicznych adresów IPv6 wszystkim urządzeniom w Internecie.",
        "Do zastąpienia protokołu TCP protokołem UDP w komunikacji lokalnej.",
    ),
    (
        19,
        "Czym jest opóźnienie kolejkowania (queuing delay) w sieci z komutacją pakietów?",
        "Czasem, jaki pakiet spędza w buforze routera lub przełącznika, oczekując na zwolnienie łącza wyjściowego przez wcześniej nadane pakiety.",
        "Czasem potrzebnym na fizyczne przebycie sygnału elektromagnetycznego przez kabel.",
        "Czasem potrzebnym użytkownikowi na wpisanie adresu strony w przeglądarce.",
        "Czasem zestawiania fizycznego połączenia telefonicznego przed wysłaniem pierwszego bitu.",
    ),
    (
        20,
        "Jaka jest główna wada klasycznej komutacji obwodów przy przesyłaniu ruchu komputerowego o charakterze impulsowym (bursty)?",
        "Zarezerwowana przepustowość kanału marnuje się w okresach ciszy, gdy nadawca chwilowo nie wysyła żadnych danych.",
        "Pakiety mogą docierać do odbiorcy w przypadkowej kolejności i wymagają sortowania.",
        "Nie ma możliwości zestawienia połączenia między dwoma urządzeniami oddalonymi o więcej niż 100 metrów.",
        "Każdy bajt danych wymaga osobnego zapytania do serwera DNS.",
    ),
    (
        20,
        "Czym jest sieć VPN (Virtual Private Network) wykorzystująca tunelowanie?",
        "Mechanizmem tworzącym bezpieczne, zwykle szyfrowane połączenie logiczne przez sieć publiczną, pozwalającym łączyć zdalne hosty lub sieci tak, jakby znajdowały się w jednej sieci prywatnej.",
        "Fizycznym kablem światłowodowym ułożonym bezpośrednio między domem użytkownika a serwerem docelowym.",
        "Protokołem zastępującym adresy IP nazwami domenowymi w sieci lokalnej.",
        "Rodzajem karty sieciowej umożliwiającej pracę bez jakichkolwiek protokołów sieciowych.",
    ),
    (
        20,
        "Czym różni się sieć z obwodami wirtualnymi od sieci datagramowej?",
        "W sieci z obwodami wirtualnymi przed przesłaniem danych wyznacza się logiczną ścieżkę i identyfikator obwodu (etykietę), a w datagramowej każdy pakiet jest trasowany niezależnie na podstawie adresu docelowego.",
        "W sieci datagramowej każdy pakiet wymaga fizycznej rezerwacji osobnego przewodu.",
        "Obwody wirtualne nie pozwalają na przesyłanie więcej niż jednego pakietu w trakcie połączenia.",
        "Sieć datagramowa nie wykorzystuje routerów ani tablic trasowania.",
    ),
    (
        21,
        "Do czego służy pole TTL (Time To Live / Hop Limit) w nagłówku pakietu IP?",
        "Ogranicza maksymalną liczbę routerów (przeskoków), przez które pakiet może przejść, zapobiegając jego nieskończonemu krążeniu w pętli trasowania.",
        "Określa dokładną godzinę, o której odbiorca musi przeczytać wiadomość.",
        "Wyznacza rozmiar okna odbiorczego w protokole TCP.",
        "Przechowuje sumę kontrolną zawartości strony internetowej.",
    ),
    (
        21,
        "Czym różni się trasowanie statyczne od dynamicznego?",
        "W trasowaniu statycznym wpisy w tablicy tras konfiguruje ręcznie administrator, a w dynamicznym routery automatycznie wymieniają informacje o topologii i kosztach za pomocą protokołów trasowania.",
        "Trasowanie statyczne działa wyłącznie w sieciach bezprzewodowych, a dynamiczne wyłącznie w sieciach światłowodowych.",
        "Trasowanie dynamiczne nie wymaga posiadania tablicy tras w pamięci routera.",
        "Trasowanie statyczne automatycznie omija uszkodzone łącza bez ingerencji administratora.",
    ),
    (
        21,
        "Na czym polega zapewnianie jakości usług (QoS – Quality of Service) w sieciach IP?",
        "Na klasyfikowaniu ruchu oraz stosowaniu mechanizmów priorytetyzacji i kolejkowania, aby zapewnić wrażliwym usługom (np. głosowi lub wideo) odpowiednie parametry opóźnień i przepływności.",
        "Na zwiększeniu fizycznej grubości przewodów miedzianych w budynku.",
        "Na blokowaniu całego ruchu szyfrowanego w celu przyspieszenia stron HTTP.",
        "Na przypisaniu wszystkim pakietom identycznego, najniższego priorytetu.",
    ),
    (
        22,
        "Na czym polega trójetapowe uzgadnianie połączenia (three-way handshake) w protokole TCP?",
        "Na wymianie segmentów SYN, SYN-ACK oraz ACK w celu ustanowienia połączenia i uzgodnienia początkowych numerów sekwencyjnych po obu stronach.",
        "Na wysłaniu trzech identycznych kopii całego pliku przed rozpoczęciem transmisji.",
        "Na trzykrotnym zapytaniu serwera DNS o adres IP odbiorcy.",
        "Na sprawdzeniu trzech różnych portów UDP w celu wyboru najszybszego z nich.",
    ),
    (
        22,
        "Jaki problem rozwiązało wprowadzenie protokołu IPv6 względem IPv4?",
        "Wyczerpanie puli 32-bitowych adresów IPv4 poprzez zastosowanie 128-bitowej przestrzeni adresowej oraz uproszczenie formatu nagłówka.",
        "Brak możliwości przesyłania plików graficznych przez protokół IPv4.",
        "Konieczność używania osobnych kabli dla ruchu TCP i ruchu UDP.",
        "Całkowity brak obsługi trasowania między różnymi sieciami lokalnymi.",
    ),
    (
        22,
        "Do czego służą numery portów w protokołach warstwy transportowej (TCP i UDP)?",
        "Pozwalają rozróżniać i kierować strumienie danych do konkretnych aplikacji lub usług działających jednocześnie na tym samym hoście.",
        "Określają fizyczny numer gniazda w przełączniku ethernetowym, do którego podłączony jest komputer.",
        "Wyznaczają maksymalną odległość w kilometrach, na jaką może zostać wysłany pakiet.",
        "Zastępują adresy MAC podczas komunikacji w sieci lokalnej Ethernet.",
    ),
    (
        23,
        "Jaką główną rolę pełni protokół DHCP w sieci IP?",
        "Automatycznie przydziela hostom parametry konfiguracji sieciowej, takie jak adres IP, maska podsieci, brama domyślna i adres serwera DNS.",
        "Tłumaczy nazwy domenowe na adresy fizyczne MAC karty sieciowej.",
        "Szyfruje pocztę elektroniczną przesyłaną między serwerami pocztowymi.",
        "Monitoruje temperaturę procesora w routerach szkieletowych.",
    ),
    (
        23,
        "Czym różni się metoda żądania HTTP GET od HTTP POST?",
        "GET służy głównie do pobierania zasobu (przekazując ewentualne parametry w adresie URL), natomiast POST przesyła dane w ciele żądania w celu ich przetworzenia lub utworzenia zasobu.",
        "GET zawsze szyfruje połączenie za pomocą TLS, a POST przesyła dane wyłącznie jawnym tekstem.",
        "POST nie może być używany do wysyłania formularzy ani plików na serwer.",
        "GET działa wyłącznie na porcie 25, a POST wyłącznie na porcie 21.",
    ),
    (
        23,
        "Jaka jest główna różnica w działaniu protokołów POP3 i IMAP przy obsłudze poczty elektronicznej?",
        "IMAP synchronizuje stan wiadomości i folderów bezpośrednio na serwerze (wygodne przy wielu urządzeniach), podczas gdy klasyczny POP3 służy głównie do pobrania wiadomości na urządzenie lokalne.",
        "POP3 służy wyłącznie do wysyłania wiadomości wychodzących, a IMAP wyłącznie do usuwania załączników.",
        "IMAP działa wyłącznie bez połączenia z siecią Internet, a POP3 wymaga stałego połączenia światłowodowego.",
        "Oba protokoły zastępują serwer DNS przy rozwiązywaniu nazw domenowych.",
    ),
    (
        24,
        "Na czym polega atak typu Man-in-the-Middle (MitM)?",
        "Na potajemnym przechwytywaniu i ewentualnym modyfikowaniu komunikacji między dwiema stronami, które są przekonane, że komunikują się bezpośrednio ze sobą.",
        "Na jednoczesnym zalaniu serwera milionami zapytań z sieci botnet w celu jego przeciążenia.",
        "Na fizycznym odłączeniu zasilania od szafy serwerowej.",
        "Na odgadnięciu hasła administratora metodą słownikową na lokalnym komputerze.",
    ),
    (
        24,
        "Jaką podstawową funkcję pełni zapora sieciowa (firewall)?",
        "Kontroluje i filtruje ruch sieciowy między segmentami sieci lub na hoście zgodnie ze zdefiniowanymi regułami bezpieczeństwa.",
        "Zwiększa przepustowość łącza internetowego poprzez kompresję sygnału radiowego.",
        "Automatycznie naprawia uszkodzone sektory na dysku twardym serwera.",
        "Zastępuje certyfikaty kryptograficzne we wszystkich przeglądarkach internetowych.",
    ),
    (
        24,
        "Czym jest zatruwanie pamięci podręcznej ARP (ARP spoofing / poisoning) w sieci lokalnej?",
        "Wysyłaniem sfałszowanych komunikatów ARP w celu powiązania własnego adresu MAC z adresem IP innego urządzenia (np. bramy domyślnej) i przechwycenia ruchu.",
        "Zapełnieniem tablicy trasowania routera wpisami z protokołu BGP.",
        "Szyfrowaniem ramek Ethernet za pomocą klucza symetrycznego AES.",
        "Blokowaniem zapytań DNS przez zaporę na serwerze pocztowym.",
    ),
)


def upgrade() -> None:
    op.bulk_insert(
        questions,
        [
            dict(
                zip(
                    (
                        "id_temat",
                        "text",
                        "correct_answer",
                        "wrong_answer_1",
                        "wrong_answer_2",
                        "wrong_answer_3",
                    ),
                    row,
                )
            )
            for row in QUESTIONS
        ],
    )


def downgrade() -> None:
    connection = op.get_bind()
    for topic_id, text, correct_answer, *_ in QUESTIONS:
        connection.execute(
            questions.delete().where(
                sa.and_(
                    questions.c.id_temat == topic_id,
                    questions.c.text == text,
                    questions.c.correct_answer == correct_answer,
                )
            )
        )