"""Add ABCD questions for each computer architecture topic.

Revision ID: 11
Revises: 10
"""

from alembic import op
import sqlalchemy as sa


revision = "11"
down_revision = "10"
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
        1,
        "Czym charakteryzuje się tzw. „wąskie gardło von Neumanna” w klasycznej architekturze komputerowej?",
        "Współdzieleniem jednej magistrali przez rozkazy i dane, co uniemożliwia jednoczesne pobranie instrukcji oraz operanda z pamięci głównej.",
        "Zbyt małą liczbą rejestrów ogólnego przeznaczenia w jednostce arytmetyczno-logicznej (ALU) względem pojemności pamięci RAM.",
        "Koniecznością stosowania dwóch fizycznie oddzielnych pamięci dla kodu programu oraz dla danych, co komplikuje budowę kompilatorów.",
        "Ograniczeniem maksymalnej częstotliwości taktowania zegara procesora wynikającym z pojemności pamięci podręcznej L1.",
    ),
    (
        1,
        "Na jakiej zasadzie opiera się skuteczność wielopoziomowej hierarchii pamięci (rejestry, cache L1/L2/L3, RAM, pamięć masowa)?",
        "Na zasadzie lokalności odwołań (czasowej i przestrzennej), zgodnie z którą programy wielokrotnie korzystają z tych samych danych oraz danych leżących pod sąsiednimi adresami.",
        "Na równomiernym rozkładzie odwołań do całej przestrzeni adresowej, co pozwala na statyczne przypisanie stron pamięci do poszczególnych poziomów.",
        "Na fakcie, że pamięć SRAM jest znacznie tańsza w produkcji na jednostkę pojemności niż pamięć DRAM, lecz charakteryzuje się większym czasem dostępu.",
        "Na mechanizmie bezpośredniego dostępu procesora do pamięci masowej z pominięciem pamięci operacyjnej RAM.",
    ),
    (
        2,
        "Jaką funkcję w typowym procesorze pełni rejestr licznika rozkazów (PC – Program Counter / IP – Instruction Pointer)?",
        "Przechowuje adres w pamięci kolejnej instrukcji, która ma zostać pobrana i wykonana przez procesor.",
        "Zlicza całkowitą liczbę rozkazów wykonanych przez procesor od momentu uruchomienia systemu operacyjnego.",
        "Przechowuje kod maszynowy aktualnie dekodowanej instrukcji w jednostce sterującej.",
        "Wskazuje adres szczytu stosu wywołań aktualnie wykonywanego wątku.",
    ),
    (
        2,
        "Czym różni się jednostka sterująca realizowana sprzętowo (hardwired) od jednostki mikroprogramowanej?",
        "Jednostka sprzętowa generuje sygnały sterujące za pomocą dedykowanych układów kombinacyjnych i sekwencyjnych, co zapewnia wyższą szybkość działania kosztem mniejszej elastyczności.",
        "Jednostka sprzętowa przechowuje sekwencje sygnałów sterujących w pamięci ROM wewnątrz procesora, co pozwala na łatwą aktualizację listy rozkazów.",
        "Jednostka mikroprogramowana jest stosowana wyłącznie w architekturach RISC ze względu na minimalny czas dekodowania prostych rozkazów.",
        "Jednostka mikroprogramowana nie wymaga zegara systemowego, ponieważ wykonuje mikrorozkazy w sposób całkowicie asynchroniczny.",
    ),
    (
        3,
        "Jaka jest podstawowa różnica między przerwaniem sprzętowym a wyjątkiem (pułapką)?",
        "Przerwanie sprzętowe jest zdarzeniem asynchronicznym generowanym przez urządzenia zewnętrzne względem wykonywanego strumienia instrukcji, natomiast wyjątek jest synchroniczny i wynika bezpośrednio z wykonania konkretnego rozkazu.",
        "Przerwania sprzętowe są obsługiwane wyłącznie w trybie użytkownika (user mode), a wyjątki wyłącznie w trybie jądra (kernel mode).",
        "Obsługa wyjątku nigdy nie wymaga zapisywania kontekstu procesora na stosie, w przeciwieństwie do obsługi przerwania sprzętowego.",
        "Wyjątki mogą być maskowane za pomocą flagi przerwań w rejestrze stanu procesora, natomiast żadnego przerwania sprzętowego nie da się zamaskować.",
    ),
    (
        3,
        "Co dzieje się w procesorze bezpośrednio przed skokiem do procedury obsługi przerwania (ISR – Interrupt Service Routine)?",
        "Procesor kończy bieżącą instrukcję, zapisuje na stosie co najmniej rejestr flag oraz licznik rozkazów (PC), a następnie ładuje do PC adres procedury pobrany z tablicy wektorów przerwań.",
        "Procesor natychmiast przerywa bieżący cykl zegarowy, czyści zawartość pamięci podręcznej L1 i przekazuje sterowanie do harmonogramu zadań systemu operacyjnego.",
        "Procesor kopiuje całą zawartość pamięci operacyjnej bieżącego procesu na dysk twardy, aby zwolnić miejsce dla procedury obsługi przerwania.",
        "Procesor przełącza się w tryb rzeczywisty (real mode) i wyłącza mechanizm stronicowania pamięci na czas trwania przerwania.",
    ),
    (
        4,
        "Dlaczego kod uzupełnieniowy do dwóch (U2) jest powszechnie stosowany do reprezentacji liczb całkowitych ze znakiem w komputerach?",
        "Zapewnia jednoznaczną reprezentację zera oraz pozwala na wykonywanie operacji dodawania i odejmowania za pomocą tego samego układu sumatora, bez oddzielnego traktowania bitu znaku.",
        "Pozwala na zapisanie dwukrotnie większego zakresu liczb dodatnich niż w kodzie znak-moduł przy tej samej liczbie bitów.",
        "Eliminuje całkowicie problem przepełnienia arytmetycznego (overflow) podczas dodawania dwóch liczb o tym samym znaku.",
        "Umożliwia bezpośrednie mnożenie liczb zmiennoprzecinkowych bez konieczności normalizacji mantysy.",
    ),
    (
        4,
        "Z jakich pól składa się standardowa reprezentacja liczby zmiennoprzecinkowej pojedynczej precyzji (32-bitowej) w standardzie IEEE 754?",
        "Z 1 bitu znaku, 8 bitów wykładnika zapisanego z obciążeniem (bias równym 127) oraz 23 bitów części ułamkowej mantysy (z niejawnym bitem wiodącym dla liczb znormalizowanych).",
        "Z 1 bitu znaku, 11 bitów wykładnika w kodzie U2 oraz 20 bitów mantysy w kodzie BCD.",
        "Z 2 bitów znaku (dla mantysy i wykładnika), 8 bitów wykładnika oraz 22 bitów mantysy.",
        "Z 1 bitu znaku, 15 bitów części całkowitej oraz 16 bitów części ułamkowej w formacie stałoprzecinkowym.",
    ),
    (
        5,
        "Czym jest architektura zestawu rozkazów (ISA – Instruction Set Architecture) na poziomie „konwencjonalnej maszyny”?",
        "Formalną specyfikacją interfejsu między sprzętem a oprogramowaniem, definiującą m.in. dostępne rozkazy, typy danych, rejestry widoczne dla programisty oraz tryby adresowania.",
        "Szczegółowym schematem bramek logicznych i połączeń tranzystorowych użytych do budowy konkretnego modelu procesora.",
        "Zestawem wywołań systemowych (syscalls) udostępnianych przez jądro systemu operacyjnego aplikacjom użytkownika.",
        "Środowiskiem uruchomieniowym tłumaczącym kod bajtowy (bytecode) w czasie rzeczywistym za pomocą kompilacji JIT.",
    ),
    (
        5,
        "Jaka jest główna rola asemblera w procesie tworzenia oprogramowania niskopoziomowego?",
        "Tłumaczenie mnemoników, etykiet i dyrektyw języka asemblera na odpowiadający im binarny kod maszynowy (plik obiektowy) w relacji zbliżonej do 1:1.",
        "Automatyczna optymalizacja algorytmów wysokiego poziomu oraz zarządzanie pamięcią dynamiczną poprzez mechanizm garbage collection.",
        "Łączenie gotowych bibliotek współdzielonych z kodem źródłowym w języku C przed uruchomieniem preprocesora.",
        "Emulowanie architektury procesora docelowego na maszynie o innej architekturze sprzętowej.",
    ),
    (
        6,
        "Na czym polega główna zaleta mechanizmu DMA (Direct Memory Access) w obsłudze urządzeń wejścia/wyjścia?",
        "Umożliwia kontrolerowi DMA bezpośrednie przesyłanie bloków danych między urządzeniem I/O a pamięcią operacyjną bez angażowania procesora w transfer każdego pojedynczego bajtu lub słowa.",
        "Eliminuje konieczność stosowania przerwań sprzętowych, ponieważ procesor nie jest w ogóle informowany o zakończeniu transferu danych.",
        "Pozwala urządzeniom zewnętrznym na bezpośrednie wykonywanie rozkazów w jednostce arytmetyczno-logicznej (ALU) procesora.",
        "Zastępuje magistralę systemową połączeniem szeregowym, co zapobiega powstawaniu konfliktów dostępu do pamięci RAM.",
    ),
    (
        6,
        "Czym charakteryzuje się technika wejścia/wyjścia odwzorowanego w pamięci (Memory-Mapped I/O)?",
        "Rejestry kontrolerów urządzeń I/O mają przypisane adresy w tej samej przestrzeni adresowej co pamięć RAM, dzięki czemu dostęp do nich odbywa się za pomocą standardowych rozkazów odczytu i zapisu pamięci.",
        "Urządzenia wejścia/wyjścia posiadają całkowicie oddzielną przestrzeń adresową i wymagają dedykowanych rozkazów procesora, takich jak IN oraz OUT.",
        "Dane z urządzeń I/O są zawsze zapisywane bezpośrednio w pamięci podręcznej L1 procesora z pominięciem pamięci operacyjnej.",
        "Dostęp do urządzeń I/O jest możliwy wyłącznie po wcześniejszym wyłączeniu jednostki zarządzania pamięcią (MMU).",
    ),
    (
        7,
        "Do której kategorii w taksonomii Flynna zaliczają się współczesne jednostki wektorowe (np. rozszerzenia AVX/SSE) wykonujące tę samą operację jednocześnie na wielu elementach tablicy?",
        "SIMD (Single Instruction, Multiple Data).",
        "SISD (Single Instruction, Single Data).",
        "MISD (Multiple Instruction, Single Data).",
        "MIMD (Multiple Instruction, Multiple Data).",
    ),
    (
        7,
        "Jaki problem rozwiązują protokoły spójności pamięci podręcznej (np. MESI) w systemach wieloprocesorowych ze wspólną pamięcią?",
        "Zapewniają, że wszystkie rdzenie procesora widzą spójną i aktualną wartość danych, gdy wiele lokalnych pamięci cache przechowuje kopię tej samej linii pamięci operacyjnej.",
        "Zapobiegają zakleszczeniom (deadlock) między wątkami aplikacji korzystającymi z tych samych semaforów w systemie operacyjnym.",
        "Synchronizują częstotliwość taktowania zegarów poszczególnych rdzeni w celu zmniejszenia poboru mocy.",
        "Rozdzielają automatycznie kod jednowątkowy na wiele niezależnych wątków wykonywanych równolegle.",
    ),
    (
        8,
        "Czym jest hazard sterowania (control hazard) w procesorze z przetwarzaniem potokowym (pipelining) i jak się go minimalizuje?",
        "Jest to opóźnienie wynikające z niepewności co do adresu kolejnej instrukcji przy rozkazach skoku warunkowego; minimalizuje się go m.in. poprzez mechanizmy przewidywania skoków (branch prediction) i wykonanie spekulatywne.",
        "Jest to sytuacja, w której dwie instrukcje próbują jednocześnie skorzystać z tej samej jednostki wykonawczej ALU; minimalizuje się go poprzez zwiększenie pojemności pamięci RAM.",
        "Jest to błąd wynikający z próby odczytu rejestru przed jego zapisaniem przez poprzednią instrukcję; minimalizuje się go wyłącznie poprzez wyłączenie pamięci podręcznej.",
        "Jest to przepełnienie bufora rozkazów podczas obsługi przerwania; minimalizuje się go poprzez obniżenie częstotliwości taktowania zegara procesora.",
    ),
    (
        8,
        "Co wynika z prawa Amdahla w kontekście optymalizacji i zrównoleglania systemu komputerowego?",
        "Maksymalne przyspieszenie programu jest ściśle ograniczone przez ułamek kodu, który musi zostać wykonany sekwencyjnie, niezależnie od tego, jak wiele procesorów dodamy do systemu.",
        "Przyspieszenie systemu rośnie zawsze liniowo wraz ze wzrostem liczby rdzeni procesora, pod warunkiem zapewnienia odpowiedniej przepustowości pamięci RAM.",
        "Podwojenie częstotliwości taktowania procesora zawsze prowadzi do dokładnie dwukrotnego skrócenia czasu wykonania dowolnego programu.",
        "Wydajność procesora wielordzeniowego zależy wyłącznie od rozmiaru pamięci podręcznej L3, a nie od stopnia zrównoleglenia algorytmu.",
    ),
    (
        1,
        "Czym różni się pamięć podręczna o odwzorowaniu bezpośrednim (direct-mapped) od w pełni asocjacyjnej (fully associative)?",
        "W direct-mapped każdy blok pamięci głównej może trafić tylko do jednej ściśle wyznaczonej linii cache, a w w pełni asocjacyjnej do dowolnej linii w pamięci cache.",
        "W direct-mapped dane zapisywane są bezpośrednio na dysku twardym, a w w pełni asocjacyjnej wyłącznie w rejestrach ALU.",
        "Pamięć w pełni asocjacyjna nie przechowuje znaczników (tagów) adresowych, natomiast direct-mapped wymaga ich przeszukiwania we wszystkich liniach.",
        "Odwzorowanie bezpośrednie dotyczy wyłącznie pamięci masowej SSD, a w pełni asocjacyjne wyłącznie pamięci ROM.",
    ),
    (
        1,
        "Jaką funkcję pełni układ MMU (Memory Management Unit) w nowoczesnym systemie komputerowym?",
        "Tłumaczy adresy wirtualne generowane przez procesor na adresy fizyczne w pamięci operacyjnej oraz kontroluje uprawnienia dostępu do stron pamięci.",
        "Generuje sygnał zegarowy dla magistrali PCI Express oraz steruje obrotami wentylatorów.",
        "Tłumaczy kod źródłowy w języku asemblera na kod maszynowy przed uruchomieniem programu.",
        "Zastępuje kontroler przerwań przy obsłudze klawiatury i myszy.",
    ),
    (
        1,
        "Dlaczego pojemność rejestrów procesora jest znacznie mniejsza niż pojemność pamięci podręcznej L3 i pamięci RAM?",
        "Ze względu na bardzo wysoki koszt powierzchni krzemu, zużycie energii oraz konieczność zapewnienia dostępu w pojedynczym cyklu zegara.",
        "Ponieważ standardy architektury komputerowej zabraniają stosowania więcej niż 8 rejestrów w dowolnym procesorze.",
        "Ponieważ rejestry są budowane z kondensatorów DRAM, które wymagają długiego czasu odświeżania.",
        "Ponieważ system operacyjny nie potrafi adresować rejestrów powyżej 64 bajtów.",
    ),
    (
        2,
        "Czym różnią się architektury CISC oraz RISC pod względem konstrukcji listy rozkazów?",
        "CISC oferuje rozbudowany zestaw złożonych rozkazów o zmiennej długości mogących wykonywać wiele operacji niskiego poziomu, a RISC stawia na mniejszy zbiór prostych rozkazów o stałej długości wykonywanych zwykle w jednym cyklu.",
        "CISC nie posiada jednostki sterującej, a RISC nie posiada jednostki arytmetyczno-logicznej.",
        "RISC działa wyłącznie w systemach bez pamięci operacyjnej, a CISC wyłącznie w kartach graficznych.",
        "CISC wykorzystuje wyłącznie kod binarny, a RISC wykonuje bezpośrednio kod tekstowy języka C.",
    ),
    (
        2,
        "Do czego służy rejestr wskaźnika bazowego ramki (BP / RBP / FP) w procesorze?",
        "Zapewnia stały punkt odniesienia wewnątrz bieżącej ramki stosu do wygodnego adresowania parametrów funkcji i zmiennych lokalnych mimo zmian wskaźnika szczytu stosu SP.",
        "Przechowuje adres początku jądra systemu operacyjnego w pamięci tylko do odczytu.",
        "Zlicza liczbę błędów strony (page fault) zgłoszonych przez jednostkę MMU.",
        "Wskazuje adres kolejnego przerwania sprzętowego oczekującego na obsługę.",
    ),
    (
        2,
        "Jaką rolę pełni dekoder instrukcji w jednostce sterującej procesora?",
        "Interpretuje kod operacji (opcode) oraz pola operandów pobranego rozkazu i wyznacza odpowiednie sygnały sterujące dla jednostek wykonawczych.",
        "Kompresuje wyniki obliczeń przed ich zapisaniem w pamięci podręcznej L1.",
        "Przelicza liczby zmiennoprzecinkowe na reprezentację dziesiętną ASCII.",
        "Zarządza przydziałem adresów IP dla zintegrowanej karty sieciowej.",
    ),
    (
        3,
        "Czym jest przerwanie programowe (software interrupt / trap)?",
        "Synchronicznym wywołaniem procedury obsługi z poziomu wykonywanego kodu (np. w celu żądania usługi jądra systemowego), realizowanym za pomocą specjalnej instrukcji procesora.",
        "Asynchronicznym sygnałem elektrycznym wysyłanym przez dysk twardy po zakończeniu odczytu sektora.",
        "Awarią zasilacza komputerowego wykrytą przez czujniki płyty głównej.",
        "Błędem kompilacji wynikającym z użycia nieistniejącego mnemonika w asemblerze.",
    ),
    (
        3,
        "Na czym polega zagnieżdżona obsługa przerwań (nested interrupts)?",
        "Na dopuszczeniu możliwości przerwania aktualnie wykonywanej procedury obsługi przerwania przez inne przerwanie o wyższym priorytecie.",
        "Na jednoczesnym wykonywaniu wszystkich procedur obsługi przerwań na jednym rdzeniu bez zapisywania rejestrów.",
        "Na całkowitym ignorowaniu wszystkich przerwań sprzętowych podczas działania systemu operacyjnego.",
        "Na przekierowaniu wszystkich przerwań do aplikacji użytkownika w trybie nieuprzywilejowanym.",
    ),
    (
        3,
        "Dlaczego procedura obsługi przerwania (ISR) powinna być możliwie krótka i szybka?",
        "Aby nie blokować obsługi innych zdarzeń w czasie rzeczywistym i nie pogarszać responsywności systemu, często zlecając cięższe prace do wykonania w późniejszym etapie.",
        "Ponieważ procesor automatycznie resetuje się, jeśli procedura ISR trwa dłużej niż dwa cykle zegara.",
        "Ponieważ podczas działania ISR pamięć operacyjna RAM jest całkowicie odłączona od zasilania.",
        "Ponieważ w procedurze ISR nie wolno używać żadnych instrukcji skoku warunkowego.",
    ),
    (
        4,
        "Jaki zakres liczb całkowitych ze znakiem można zapisać na n bitach w kodzie uzupełnieniowym do dwóch (U2)?",
        "Od -2^(n-1) do 2^(n-1) - 1.",
        "Od -2^(n-1) + 1 do 2^(n-1).",
        "Od 0 do 2^n - 1.",
        "Od -2^n do 2^n.",
    ),
    (
        4,
        "Czym różni się przesunięcie arytmetyczne w prawo od przesunięcia logicznego w prawo na liczbie binarnej ze znakiem?",
        "Przesunięcie arytmetyczne w prawo powiela najbardziej znaczący bit (bit znaku), zachowując znak liczby w kodzie U2, natomiast przesunięcie logiczne wstawia z lewej strony zero.",
        "Przesunięcie logiczne w prawo mnoży liczbę przez 2, a przesunięcie arytmetyczne dzieli ją przez 10.",
        "Przesunięcie arytmetyczne w prawo działa wyłącznie na liczbach zmiennoprzecinkowych IEEE 754.",
        "Oba przesunięcia działają identycznie dla dowolnych liczb ujemnych.",
    ),
    (
        4,
        "Jakie wartości specjalne oprócz zwykłych liczb znormalizowanych potrafi reprezentować standard IEEE 754?",
        "Zera ze znakiem (+0 i -0), nieskończoności (+∞ i -∞), liczby zdenormalizowane (subnormalne) oraz wartość NaN (Not a Number).",
        "Wyłącznie liczby całkowite bez znaku oraz kody znaków Unicode UTF-8.",
        "Wyłącznie ułamki dziesiętne o skończonym rozwinięciu bez możliwości zapisu zera.",
        "Wyłącznie liczby zespolone o stałej części urojonej równej 1.",
    ),
    (
        5,
        "Czym jest natychmiastowy tryb adresowania (immediate addressing) w rozkazie maszynowym?",
        "Trybem, w którym wartość operanda jest zapisana bezpośrednio jako stała wewnątrz samego słowa rozkazu, bez konieczności dodatkowego odczytu z pamięci.",
        "Trybem, w którym adres operanda jest obliczany jako suma zawartości dwóch rejestrów indeksowych.",
        "Trybem pozwalającym na bezpośredni dostęp aplikacji użytkownika do rejestrów kontrolera dysku.",
        "Trybem, w którym procesor pobiera operand zawsze z wierzchołka stosu systemowego.",
    ),
    (
        5,
        "Jaką funkcję pełnią etykiety (labels) w kodzie źródłowym w języku asemblera?",
        "Nadają symboliczne nazwy adresom instrukcji lub danych w pamięci, dzięki czemu asembler i linker mogą automatycznie wyliczyć docelowe adresy skoków i odwołań.",
        "Służą wyłącznie jako komentarze ignorowane całkowicie na każdym etapie translacji i linkowania.",
        "Określają priorytet wątku dla planisty systemu operacyjnego.",
        "Zastępują rejestry procesora podczas wykonywania operacji zmiennoprzecinkowych.",
    ),
    (
        5,
        "Co odróżnia mikroarchitekturę procesora od jego architektury zestawu rozkazów (ISA)?",
        "ISA określa co procesor robi z punktu widzenia programisty (zestaw rozkazów i rejestrów), a mikroarchitektura opisuje jak ten zestaw jest fizycznie zrealizowany sprzętowo (np. długość potoku, wielkość cache).",
        "ISA dotyczy wyłącznie oprogramowania w językach skryptowych, a mikroarchitektura wyłącznie urządzeń zewnętrznych USB.",
        "Mikroarchitektura jest identyczna dla wszystkich procesorów na świecie, a ISA zmienia się w każdym modelu.",
        "ISA opisuje wyłącznie napięcie zasilania rdzenia, a mikroarchitektura wyłącznie obudowę układu scalonego.",
    ),
    (
        6,
        "Czym różni się wejście/wyjście izolowane (Port-Mapped I/O) od odwzorowanego w pamięci (Memory-Mapped I/O)?",
        "W Port-Mapped I/O urządzenia mają oddzielną przestrzeń adresową portów i wymagają specjalnych instrukcji procesora (np. IN/OUT), podczas gdy w Memory-Mapped I/O dzielą przestrzeń adresową z pamięcią RAM.",
        "W Port-Mapped I/O urządzenia nie posiadają żadnych rejestrów kontrolnych i komunikują się wyłącznie przez sieć.",
        "Memory-Mapped I/O wymaga wyłączenia pamięci RAM na czas przesyłania danych z urządzenia.",
        "Port-Mapped I/O jest stosowane wyłącznie w bezprzewodowych urządzeniach Bluetooth.",
    ),
    (
        6,
        "Na czym polega arbitraż magistrali (bus arbitration) w systemach ze współdzieloną magistralą?",
        "Na rozstrzyganiu, które z wielu urządzeń żądających dostępu do magistrali (np. procesor lub kontroler DMA) uzyska prawo do jej użycia w danym momencie.",
        "Na szyfrowaniu wszystkich sygnałów przesyłanych między procesorem a pamięcią podręczną.",
        "Na konwersji sygnału analogowego z karty dźwiękowej na postać cyfrową.",
        "Na automatycznym usuwaniu nieużywanych sterowników z systemu operacyjnego.",
    ),
    (
        6,
        "Czym różni się urządzenie znakowe od urządzenia blokowego w podsystemie wejścia/wyjścia?",
        "Urządzenie znakowe przesyła dane jako strumień pojedynczych bajtów/znaków bez swobodnego adresowania (np. klawiatura, port szeregowy), a blokowe operuje na adresowalnych blokach danych o stałym rozmiarze (np. dysk SSD).",
        "Urządzenie znakowe może przesyłać wyłącznie litery alfabetu łacińskiego, a blokowe wyłącznie liczby.",
        "Urządzenie blokowe nigdy nie korzysta z buforowania ani mechanizmu DMA.",
        "Urządzenie znakowe jest zawsze wbudowane wewnątrz jądra procesora.",
    ),
    (
        7,
        "Czym różnią się systemy wieloprocesorowe symetryczne (SMP) od asymetrycznych (AMP)?",
        "W SMP wszystkie równorzędne procesory/rdzenie współdzielą pamięć główną i są zarządzane przez jedną wspólną instancję systemu operacyjnego, mogącego przydzielić dowolne zadanie dowolnemu rdzeniowi.",
        "W SMP każdy procesor ma zupełnie inny zestaw rozkazów (ISA) i nie może wykonywać kodu innego procesora.",
        "W AMP wszystkie procesory dzielą jedną wspólną pamięć podręczną L1 bez protokołów spójności.",
        "W SMP tylko jeden wybrany procesor ma dostęp do pamięci RAM, a pozostałe działają bez pamięci.",
    ),
    (
        7,
        "Na czym polega równoległość na poziomie instrukcji (ILP – Instruction-Level Parallelism)?",
        "Na jednoczesnym przetwarzaniu wielu niezależnych instrukcji z pojedynczego strumienia programu za pomocą technik takich jak przetwarzanie potokowe czy architektura superskalarna.",
        "Na uruchamianiu wielu kopii tej samej aplikacji na osobnych serwerach w klastrze obliczeniowym.",
        "Na ręcznym dzieleniu bazy danych na wiele oddzielnych plików na dysku.",
        "Na wykonywaniu każdej instrukcji programu dwukrotnie w celu wykrycia błędów parzystości.",
    ),
    (
        7,
        "Czym charakteryzują się jednostki obliczeniowe GPU w porównaniu z klasycznymi rdzeniami CPU pod kątem przetwarzania równoległego?",
        "Posiadają tysiące prostszych rdzeni zoptymalizowanych pod kątem wysokiej przepustowości i równoległego wykonywania tych samych operacji na dużych zbiorach danych (SIMT/SIMD).",
        "Posiadają pojedynczy, bardzo rozbudowany rdzeń zoptymalizowany wyłącznie pod kątem niskich opóźnień kodu jednowątkowego.",
        "Nie posiadają własnej pamięci ani rejestrów i wykonują obliczenia wyłącznie w pamięci cache CPU.",
        "Służą wyłącznie do obsługi przerwań zegarowych systemu operacyjnego.",
    ),
    (
        8,
        "Co oznaczają pojęcia przepustowości (throughput) oraz opóźnienia (latency) w ocenie wydajności procesora i systemu?",
        "Opóźnienie to czas potrzebny na ukończenie pojedynczej operacji od początku do końca, a przepustowość to liczba operacji ukończonych w jednostce czasu.",
        "Opóźnienie to maksymalna częstotliwość zegara w gigahercach, a przepustowość to pojemność dysku twardego.",
        "Oba pojęcia oznaczają dokładnie tę samą wielkość fizyczną mierzoną w bajtach.",
        "Przepustowość mierzy się wyłącznie w stanie spoczynku procesora, a opóźnienie wyłącznie przy wyłączonym cache.",
    ),
    (
        8,
        "W jaki sposób spekulatywne przewidywanie skoków (branch prediction) poprawia wydajność głębokich potoków wykonawczych?",
        "Pozwala procesorowi pobierać i wstępnie wykonywać instrukcje z najbardziej prawdopodobnej ścieżki przed ostatecznym obliczeniem warunku skoku, unikając przestojów potoku przy trafnej predykcji.",
        "Usuwa wszystkie rozkazy warunkowe z pliku wykonywalnego przed załadowaniem go do pamięci RAM.",
        "Zwiększa napięcie zasilania pamięci RAM podczas każdego odczytu danych.",
        "Gwarantuje, że żaden rozkaz skoku nigdy nie zostanie wykonany w trakcie działania programu.",
    ),
    (
        8,
        "Dlaczego współczesne procesory skalują wydajność głównie przez zwiększanie liczby rdzeni i efektywność energetyczną zamiast dalszego gwałtownego podnoszenia częstotliwości zegara?",
        "Ze względu na gwałtowny wzrost poboru mocy dynamicznej i wydzielanego ciepła wraz ze wzrostem częstotliwości i napięcia (tzw. ściana mocy – power wall).",
        "Ponieważ prawa fizyki uniemożliwiają budowę tranzystorów przełączających się szybciej niż 1 GHz.",
        "Ponieważ systemy operacyjne nie potrafią mierzyć czasu przy taktowaniu wyższym niż 4 GHz.",
        "Ponieważ wyższa częstotliwość zegara zawsze zmniejsza pojemność pamięci operacyjnej RAM.",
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