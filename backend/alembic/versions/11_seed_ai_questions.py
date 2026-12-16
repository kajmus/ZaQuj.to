"""Add ABCD questions for each artificial intelligence topic.

Revision ID: 12
Revises: 11
"""

from alembic import op
import sqlalchemy as sa


revision = "12"
down_revision = "11"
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
        73,
        "Czym różni się uczenie nadzorowane od uczenia nienadzorowanego w kontekście danych treningowych?",
        "Uczenie nadzorowane wykorzystuje zbiór danych zawierający etykiety (wartości docelowe), natomiast uczenie nienadzorowane operuje na danych nieetykietowanych w celu wykrycia ich ukrytej struktury.",
        "Uczenie nadzorowane służy wyłącznie do redukcji wymiarowości, a uczenie nienadzorowane wyłącznie do klasyfikacji binarnej.",
        "Uczenie nienadzorowane wymaga interakcji agenta ze środowiskiem i systemu nagród, w przeciwieństwie do uczenia nadzorowanego.",
        "Uczenie nadzorowane nie wymaga podziału na zbiór treningowy i testowy, ponieważ etykiety gwarantują brak przeuczenia.",
    ),
    (
        73,
        "Na czym polega główna idea uczenia ze wzmocnieniem (Reinforcement Learning)?",
        "Agent uczy się optymalnej polityki działania poprzez interakcję ze środowiskiem, maksymalizując skumulowaną nagrodę otrzymywaną za podejmowane akcje.",
        "Model uczy się na podstawie statycznego zbioru danych, minimalizując błąd średniokwadratowy względem znanych etykiet.",
        "Algorytm grupuje obiekty o podobnych cechach w rozłączne klastry bez udziału funkcji celu.",
        "System wykorzystuje wyłącznie drzewa decyzyjne do przewidywania wartości ciągłych w szeregach czasowych.",
    ),
    (
        74,
        "Jaką rolę pełni funkcja sigmoidalna (logistyczna) w modelu regresji logistycznej?",
        "Przekształca liniową kombinację cech na wartość z przedziału od 0 do 1, którą można interpretować jako prawdopodobieństwo przynależności do klasy pozytywnej.",
        "Służy do eliminacji cech skorelowanych przed rozpoczęciem procesu uczenia modelu.",
        "Zamienia problem klasyfikacji binarnej na problem klasteryzacji hierarchicznej.",
        "Gwarantuje, że funkcja kosztu staje się funkcją liniową względem wag modelu.",
    ),
    (
        74,
        "Jakie jest znaczenie współczynnika uczenia (learning rate) w metodzie gradientu prostego (Gradient Descent)?",
        "Określa rozmiar kroku w kierunku przeciwnym do gradientu funkcji kosztu; zbyt duży może prowadzić do rozbieżności, a zbyt mały do bardzo wolnej zbieżności.",
        "Definiuje maksymalną liczbę cech, które mogą zostać użyte w procesie minimalizacji funkcji kosztu.",
        "Wyznacza liczbę warstw ukrytych wymaganych do osiągnięcia minimum globalnego.",
        "Służy do losowego zerowania wag modelu po każdej epoce w celu przyspieszenia obliczeń.",
    ),
    (
        75,
        "Dlaczego normalizacja lub standaryzacja danych jest kluczowa dla algorytmów takich jak k-NN, SVM czy sieci neuronowe z gradientem prostym?",
        "Zapobiega dominacji cech o dużych zakresach wartości nad cechami o małych zakresach w obliczeniach odległości oraz przyspiesza zbieżność metod gradientowych.",
        "Automatycznie usuwa wszystkie wartości odstające (outliery) ze zbioru treningowego.",
        "Zwiększa wymiarowość przestrzeni cech, co ułatwia liniową separowalność klas.",
        "Eliminuje całkowicie potrzebę stosowania walidacji krzyżowej podczas oceny modelu.",
    ),
    (
        75,
        "Czym różni się standaryzacja (Z-score) od normalizacji Min-Max?",
        "Standaryzacja przekształca dane tak, aby miały średnią równą 0 i odchylenie standardowe równe 1, natomiast normalizacja Min-Max skaluje wartości do zadanego przedziału (najczęściej [0, 1]).",
        "Standaryzacja skaluje dane wyłącznie do przedziału [0, 1], a normalizacja Min-Max wymaga, aby dane miały rozkład normalny.",
        "Normalizacja Min-Max jest całkowicie odporna na wartości odstające, natomiast standaryzacja zawsze obcina wartości powyżej 1.",
        "Standaryzację stosuje się wyłącznie do zmiennych kategorycznych, a normalizację Min-Max wyłącznie do zmiennych tekstowych.",
    ),
    (
        76,
        "Skąd wynika określenie „naiwny” w nazwie Naiwnego Klasyfikatora Bayesa?",
        "Z założenia o warunkowej niezależności wszystkich cech opisujących obiekt pod warunkiem znajomości jego klasy.",
        "Z faktu, że klasyfikator ten nie wykorzystuje twierdzenia Bayesa do obliczania prawdopodobieństwa a posteriori.",
        "Z założenia, że wszystkie klasy w zbiorze danych występują zawsze z dokładnie takim samym prawdopodobieństwem a priori.",
        "Z braku możliwości obsługi więcej niż dwóch klas decyzyjnych jednocześnie.",
    ),
    (
        76,
        "Jaki problem rozwiązuje wygładzanie Laplace’a (Laplace smoothing) w Naiwnym Klasyfikatorze Bayesa?",
        "Zapobiega zerowaniu się całego iloczynu prawdopodobieństw warunkowych, gdy dana wartość cechy nie wystąpiła w zbiorze treningowym dla określonej klasy.",
        "Eliminuje problem współliniowości cech poprzez redukcję ich liczby przed treningiem.",
        "Przekształca rozkład dyskretny cech na rozkład normalny o wariancji równej 1.",
        "Zmniejsza złożoność obliczeniową klasyfikatora z kwadratowej na logarytmiczną.",
    ),
    (
        77,
        "Dlaczego algorytm k-najbliższych sąsiadów (k-NN) nazywany jest modelem leniwego uczenia (lazy learning)?",
        "Ponieważ nie buduje jawnego modelu podczas fazy treningu, lecz jedynie zapamiętuje zbiór uczący, a właściwe obliczenia wykonuje dopiero w momencie klasyfikacji nowego obiektu.",
        "Ponieważ wykorzystuje metodę gradientu prostego z bardzo małym współczynnikiem uczenia.",
        "Ponieważ losowo odrzuca połowę danych treningowych w celu skrócenia czasu działania.",
        "Ponieważ wymaga wielokrotnego przetrenowania przed każdą pojedynczą predykcją.",
    ),
    (
        77,
        "Czym różni się klasyfikator minimalno-odległościowy (NM – Nearest Mean) od algorytmu k-NN?",
        "Klasyfikator minimalno-odległościowy przypisuje nowy obiekt do klasy o najbliższym centroidzie (średniej klasy), natomiast k-NN szuka k najbliższych pojedynczych obiektów ze zbioru treningowego.",
        "Klasyfikator minimalno-odległościowy zawsze wymaga obliczenia odległości do wszystkich próbek treningowych, a k-NN tylko do wektorów nośnych.",
        "Klasyfikator minimalno-odległościowy działa wyłącznie dla danych tekstowych, podczas gdy k-NN wyłącznie dla obrazów.",
        "Algorytm k-NN nie zależy od wybranej metryki odległości, w przeciwieństwie do klasyfikatora minimalno-odległościowego.",
    ),
    (
        78,
        "Jaki jest główny cel algorytmu PCA (Analiza Głównych Składowych) w redukcji wymiarowości danych?",
        "Znalezienie nowego zbioru wzajemnie ortogonalnych zmiennych (głównych składowych), które maksymalizują zachowaną wariancję danych przy jednoczesnym zmniejszeniu liczby wymiarów.",
        "Wybór podzbioru oryginalnych cech, które mają najwyższą korelację z etykietą klasy w uczeniu nadzorowanym.",
        "Podział zbioru danych na k rozłącznych klastrów poprzez minimalizację odległości wewnątrzklastrowych.",
        "Zwiększenie liczby cech poprzez dodanie ich kombinacji wielomianowych w celu poprawy dokładności klasyfikacji.",
    ),
    (
        78,
        "Jakie obiekty matematyczne wyznacza się na podstawie macierzy kowariancji danych w algorytmie PCA?",
        "Wektory własne (wyznaczające kierunki głównych składowych) oraz odpowiadające im wartości własne (określające wielkość wariancji wzdłuż tych kierunków).",
        "Pochodne cząstkowe funkcji kosztu entropii krzyżowej względem wag sieci.",
        "Macierz pomyłek (confusion matrix) dla wszystkich par klas decyzyjnych.",
        "Współczynniki regresji liniowej metodą najmniejszych kwadratów.",
    ),
    (
        79,
        "Na czym polega metoda k-krotnej walidacji krzyżowej (k-fold cross-validation)?",
        "Na podziale zbioru danych na k rozłącznych podzbiorów, a następnie k-krotnym trenowaniu modelu na k-1 podzbiorach i testowaniu na pozostałym jednym, uśredniając końcowy wynik.",
        "Na jednokrotnym losowym podziale danych na zbiór treningowy (80%) i testowy (20%) oraz k-krotnym uruchomieniu tego samego treningu.",
        "Na trenowaniu k różnych algorytmów uczenia maszynowego na całym zbiorze danych bez wydzielania zbioru testowego.",
        "Na usuwaniu k najgorszych próbek ze zbioru danych w każdej iteracji uczenia.",
    ),
    (
        79,
        "Jaki jest główny cel stosowania walidacji krzyżowej w uczeniu maszynowym?",
        "Uzyskanie bardziej wiarygodnej oceny zdolności generalizacji modelu oraz wykrycie przeuczenia (overfittingu), szczególnie przy ograniczonej liczbie danych.",
        "Bezpośrednie przyspieszenie procesu treningu modelu o czynnik równy liczbie podzbiorów k.",
        "Automatyczne zbalansowanie klas w zbiorze danych poprzez generowanie syntetycznych próbek.",
        "Zastąpienie funkcji kosztu w procesie optymalizacji wag sieci neuronowej.",
    ),
    (
        80,
        "Czym różni się podejście algorytmu SVM (Maszyny Wektorów Nośnych) od algorytmu k-NN w fazie predykcji?",
        "SVM wyznacza podczas treningu hiperpłaszczyznę rozdzielającą o maksymalnym marginesie i w predykcji korzysta tylko z wektorów nośnych, podczas gdy k-NN musi obliczać odległość do wszystkich punktów treningowych.",
        "SVM wymaga zapamiętania całego zbioru treningowego, natomiast k-NN redukuje zbiór danych do kilku parametrów wagowych.",
        "k-NN wykorzystuje tzw. sztuczkę jądrową (kernel trick) do rzutowania danych w przestrzeń wyższego wymiaru, czego nie potrafi SVM.",
        "SVM służy wyłącznie do uczenia nienadzorowanego, podczas gdy k-NN wyłącznie do uczenia nadzorowanego.",
    ),
    (
        80,
        "Jaką rolę pełni tzw. sztuczka jądrowa (kernel trick) w algorytmie SVM?",
        "Pozwala na znalezienie nieliniowej granicy decyzyjnej poprzez niejawne odwzorowanie danych do przestrzeni cech o wyższym wymiarze bez konieczności jawnego obliczania współrzędnych w tej przestrzeni.",
        "Służy do automatycznego doboru optymalnej liczby sąsiadów k w przestrzeni euklidesowej.",
        "Zmniejsza liczbę wymiarów danych wejściowych w sposób identyczny jak algorytm PCA.",
        "Eliminuje wszystkie wektory nośne, które leżą wewnątrz marginesu bezpieczeństwa.",
    ),
    (
        81,
        "Jakie kryteria są najczęściej stosowane do wyboru najlepszego podziału w węzłach drzewa decyzyjnego dla problemu klasyfikacji?",
        "Zysk informacyjny (oparty na entropii) oraz indeks Giniego (Gini impurity).",
        "Błąd średniokwadratowy (MSE) oraz współczynnik determinacji R2.",
        "Odległość Mahalanobisa oraz podobieństwo cosinusowe.",
        "Wartość funkcji sigmoidalnej oraz współczynnik korelacji Pearsona.",
    ),
    (
        81,
        "W jaki sposób las losowy (Random Forest) redukuje problem przeuczenia (wysokiej wariancji) typowy dla pojedynczego drzewa decyzyjnego?",
        "Łączy predykcje wielu drzew trenowanych na losowych próbkach bootstrapowych (bagging) oraz losowych podzbiorach cech w każdym węźle, co zmniejsza korelację między drzewami.",
        "Przycinając wszystkie drzewa w lesie do głębokości dokładnie jednego poziomu (stumps) i stosując zawsze ten sam zestaw cech.",
        "Zastępując wszystkie węzły decyzyjne modelami regresji liniowej.",
        "Trenując kolejne drzewa wyłącznie na tych samych danych bez żadnego elementu losowości.",
    ),
    (
        82,
        "Jakie jest główne ograniczenie pojedynczego perceptronu (jednowarstwowego)?",
        "Potrafi poprawnie sklasyfikować wyłącznie zbiory danych, które są liniowo separowalne (nie radzi sobie np. z funkcją logiczną XOR).",
        "Nie potrafi przetwarzać danych wejściowych o wartościach rzeczywistych, a jedynie wartości binarne.",
        "Wymaga zastosowania algorytmu wstecznej propagacji błędu (backpropagation) przez wiele warstw ukrytych.",
        "Zawsze zbiega do rozwiązania optymalnego w dokładnie jednej iteracji, niezależnie od danych.",
    ),
    (
        82,
        "W jaki sposób obliczane jest wyjście klasycznego perceptronu Rosenblatta?",
        "Jako wynik zastosowania progowej (skokowej) funkcji aktywacji na sumie ważonej sygnałów wejściowych powiększonej o wyraz wolny (bias).",
        "Jako średnia arytmetyczna wszystkich cech wejściowych bez użycia jakichkolwiek wag.",
        "Jako iloczyn wszystkich cech wejściowych poddany działaniu funkcji softmax.",
        "Jako odległość euklidesowa wektora wejściowego od wektora wag.",
    ),
    (
        73,
        "Czym w uczeniu nadzorowanym różni się zadanie klasyfikacji od zadania regresji?",
        "Klasyfikacja przewiduje dyskretną etykietę klasy, natomiast regresja przewiduje ciągłą wartość liczbową.",
        "Klasyfikacja nie wymaga etykiet w zbiorze treningowym, a regresja wymaga ich wyłącznie w zbiorze testowym.",
        "Regresja służy wyłącznie do grupowania obrazów, a klasyfikacja wyłącznie do prognozowania pogody.",
        "Oba zadania przewidują wyłącznie wartości binarne ze zbioru {0, 1}.",
    ),
    (
        73,
        "Jakim przykładem zadania z zakresu uczenia nienadzorowanego jest algorytm k-średnich (k-means)?",
        "Klasteryzacją (grupowaniem), czyli podziałem nieetykietowanych obiektów na k grup o zbliżonych cechach.",
        "Klasyfikacją wieloklasową opartą na etykietach nadanych przez eksperta.",
        "Regresją liniową minimalizującą błąd bezwzględny na danych treningowych.",
        "Uczeniem strategii gry poprzez system kar i nagród.",
    ),
    (
        73,
        "Czym jest uczenie częściowo nadzorowane (semi-supervised learning)?",
        "Podejściem łączącym niewielki zbiór danych z etykietami z dużym zbiorem danych nieetykietowanych podczas treningu modelu.",
        "Trenowaniem modelu wyłącznie na danych testowych bez użycia zbioru treningowego.",
        "Metodą polegającą na ręcznym odrzuceniu połowy cech przed każdym uruchomieniem algorytmu.",
        "Uczeniem ze wzmocnieniem, w którym agent otrzymuje nagrodę tylko raz na milion kroków.",
    ),
    (
        74,
        "Jaka funkcja kosztu jest standardowo minimalizowana podczas treningu modelu regresji logistycznej?",
        "Entropia krzyżowa (log-loss / binary cross-entropy).",
        "Błąd średniokwadratowy (MSE) z regularyzacją opartą na indeksie Giniego.",
        "Suma odległości euklidesowych od centroidów klastrów.",
        "Wyznacznik macierzy kowariancji cech wejściowych.",
    ),
    (
        74,
        "Czym różni się stochastyczny spadek po gradiencie (SGD) od klasycznego wsadowego spadku po gradiencie (Batch Gradient Descent)?",
        "SGD aktualizuje wagi modelu na podstawie pojedynczego przykładu (lub małej próbki mini-batch) w każdym kroku, a Batch GD oblicza gradient na całym zbiorze treningowym przed aktualizacją.",
        "SGD nie wymaga obliczania pochodnych funkcji kosztu i losuje nowe wagi w każdej epoce.",
        "Batch GD działa wyłącznie dla modeli drzewiastych, a SGD wyłącznie dla algorytmu k-NN.",
        "SGD zawsze zatrzymuje się po dokładnie jednej iteracji z wynikiem globalnie optymalnym.",
    ),
    (
        74,
        "Dlaczego funkcja kosztu w regresji logistycznej z entropią krzyżową jest szczególnie dogodna do optymalizacji metodą gradientu prostego?",
        "Jest funkcją wypukłą, co gwarantuje brak lokalnych minimów innych niż minimum globalne.",
        "Jest funkcją stałą o zerowym gradiencie w całej dziedzinie.",
        "Przyjmuje wyłącznie wartości całkowite i nie wymaga obliczeń zmiennoprzecinkowych.",
        "Eliminuje całkowicie ryzyko przeuczenia nawet przy nieskończonej liczbie cech.",
    ),
    (
        75,
        "Która metoda skalowania cech jest najbardziej wrażliwa na obecność skrajnych wartości odstających (outlierów)?",
        "Normalizacja Min-Max, ponieważ wartości minimalna i maksymalna bezpośrednio wyznaczają granice przedziału skalowania.",
        "Skalowanie odporne (Robust Scaler) oparte na medianie i rozstępie ćwiartkowym (IQR).",
        "Kodowanie one-hot zmiennych kategorycznych.",
        "Przypisanie stałej wagi równej 1 wszystkim kolumnom.",
    ),
    (
        75,
        "W jakim przypadku normalizacja L2 wektora cech (skalowanie każdego wiersza do długości jednostkowej) jest szczególnie przydatna?",
        "Gdy liczy się kierunek wektora cech lub udział poszczególnych składowych niezależnie od jego długości, np. w analizie tekstu (TF-IDF) i podobieństwie cosinusowym.",
        "Gdy chcemy zamienić wszystkie zmienne ciągłe na zmienne binarne o wartościach 0 i 1.",
        "Gdy trenujemy pojedyncze drzewo decyzyjne wrażliwe na jednostki miary.",
        "Gdy chcemy usunąć z macierzy danych wszystkie kolumny o zerowej średniej.",
    ),
    (
        75,
        "Dlaczego dla klasycznych drzew decyzyjnych i lasów losowych normalizacja lub standaryzacja cech zazwyczaj nie zmienia struktury podziałów?",
        "Ponieważ drzewa dokonują podziałów na podstawie progów pojedynczych cech niezależnie, co jest niezmiennicze względem monotonicznych przekształceń skali.",
        "Ponieważ drzewa decyzyjne automatycznie zamieniają wszystkie cechy na rozkład normalny przed każdym węzłem.",
        "Ponieważ drzewa decyzyjne nie wykorzystują wartości liczbowych cech podczas uczenia.",
        "Ponieważ lasy losowe obliczają odległość euklidesową wyłącznie na cechach binarnych.",
    ),
    (
        76,
        "Który wariant Naiwnego Klasyfikatora Bayesa jest najczęściej stosowany w klasyfikacji dokumentów tekstowych na podstawie liczby wystąpień słów?",
        "Wielomianowy Naiwny Klasyfikator Bayesa (Multinomial Naive Bayes).",
        "Gaussowski Naiwny Klasyfikator Bayesa zakładający ciągły rozkład normalny każdej cechy.",
        "Regresyjny Klasyfikator Bayesa oparty na drzewach wzmacnianych gradientowo.",
        "Klasyfikator Bayesa oparty wyłącznie na analizie głównych składowych.",
    ),
    (
        76,
        "Dlaczego w praktycznej implementacji Naiwnego Klasyfikatora Bayesa często sumuje się logarytmy prawdopodobieństw zamiast mnożyć same prawdopodobieństwa?",
        "Aby uniknąć niedomiaru zmiennoprzecinkowego (arithmetic underflow) przy mnożeniu wielu bardzo małych ułamków oraz zamienić mnożenie na szybsze dodawanie.",
        "Ponieważ twierdzenie Bayesa obowiązuje wyłącznie dla liczb większych od jedności.",
        "Ponieważ logarytmowanie automatycznie usuwa założenie o warunkowej niezależności cech.",
        "Ponieważ prawdopodobieństwa warunkowe przyjmują często wartości ujemne.",
    ),
    (
        76,
        "Jakie założenie o rozkładzie cech ciągłych przyjmuje Gaussowski Naiwny Klasyfikator Bayesa (Gaussian Naive Bayes)?",
        "Zakłada, że wartości każdej cechy ciągłej w obrębie danej klasy pochodzą z rozkładu normalnego (Gaussa).",
        "Zakłada, że wszystkie cechy ciągłe przyjmują wyłącznie wartości ze zbioru {0, 1}.",
        "Zakłada, że wszystkie klasy mają identyczną macierz kowariancji równą macierzy zerowej.",
        "Zakłada, że cechy są silnie skorelowane liniowo w każdej klasie.",
    ),
    (
        77,
        "Na czym polega tzw. przekleństwo wymiarowości (curse of dimensionality) w kontekście algorytmu k-NN?",
        "Wraz ze wzrostem liczby wymiarów przestrzeń staje się coraz bardziej rzadka, a odległości między punktami stają się do siebie zbliżone, co pogarsza trafność wyboru najbliższych sąsiadów.",
        "Algorytm k-NN nie potrafi obliczyć odległości euklidesowej dla wektorów mających więcej niż trzy współrzędne.",
        "W wysokich wymiarach algorytm k-NN zawsze przypisuje wszystkie obiekty do tej samej klasy.",
        "Zwiększenie liczby cech zmniejsza czas obliczeń w predykcji do stałego O(1).",
    ),
    (
        77,
        "Jaka jest rola ważenia głosów odwrotnością odległości w algorytmie k-NN?",
        "Nadaje bliższym sąsiadom większy wpływ na ostateczną decyzję niż sąsiadom położonym dalej w obrębie wybranego k.",
        "Całkowicie ignoruje wszystkich sąsiadów poza jednym najdalszym punktem w zbiorze.",
        "Zamienia metrykę euklidesową na liczbę wspólnych słów w etykietach klas.",
        "Wymusza, aby wartość parametru k była zawsze liczbą parzystą.",
    ),
    (
        77,
        "Co się dzieje z granicą decyzyjną klasyfikatora k-NN, gdy wybierzemy bardzo małą wartość k (np. k = 1)?",
        "Granica decyzyjna staje się bardzo złożona i nieregularna, przez co model ma niskie obciążenie (bias), ale wysoką wariancję i łatwo dopasowuje się do szumu.",
        "Granica decyzyjna staje się pojedynczą hiperpłaszczyzną liniową niezależną od danych.",
        "Model zawsze zwraca klasę większościową całego zbioru treningowego.",
        "Czas predykcji rośnie wykładniczo względem liczby klas decyzyjnych.",
    ),
    (
        78,
        "Dlaczego przed zastosowaniem algorytmu PCA należy wycentrować dane (odjąć średnią każdej cechy) oraz często je wystandaryzować?",
        "Centrowanie zapewnia, że główna składowa przechodzi przez środek chmury punktów, a standaryzacja zapobiega dominacji cech wyrażonych w większych jednostkach skali.",
        "Ponieważ algorytm PCA działa wyłącznie na danych składających się z liczb całkowitych nieujemnych.",
        "Ponieważ centrowanie usuwa wszystkie wartości własne mniejsze od zera.",
        "Ponieważ bez standaryzacji macierz kowariancji nie jest symetryczna.",
    ),
    (
        78,
        "Jaką własność mają kolejne główne składowe (PC1, PC2, ...) wyznaczone przez algorytm PCA?",
        "Są wzajemnie ortogonalne (nieskorelowane) i uporządkowane malejąco według wielkości wyjaśnianej wariancji danych.",
        "Są identyczne z oryginalnymi kolumnami danych posortowanymi alfabetycznie.",
        "Każda kolejna składowa wyjaśnia większą część wariancji niż poprzednia.",
        "Są zawsze równoległe do hiperpłaszczyzny rozdzielającej w algorytmie SVM.",
    ),
    (
        78,
        "Czy algorytm PCA jest metodą uczenia nadzorowanego czy nienadzorowanego?",
        "Nienadzorowanego, ponieważ wyznacza kierunki maksymalnej wariancji wyłącznie na podstawie cech wejściowych X bez korzystania z etykiet klas y.",
        "Nadzorowanego, ponieważ wymaga podania etykiet klas dla każdego przykładu treningowego.",
        "Ze wzmocnieniem, ponieważ nagradza model za każdą usuniętą zmienną.",
        "Półnadzorowanego, ponieważ działa wyłącznie wtedy, gdy połowa danych ma znane etykiety.",
    ),
    (
        79,
        "Kiedy warto stosować stratyfikowaną k-krotną walidację krzyżową (Stratified k-Fold)?",
        "W zadaniach klasyfikacji (zwłaszcza przy niezbalansowanych klasach), aby w każdym z k podzbiorów zachować zbliżone proporcje klas jak w całym zbiorze.",
        "Wyłącznie w zadaniach regresji, gdy zmienna docelowa ma rozkład jednostajny.",
        "Gdy chcemy, aby jeden z podzbiorów walidacyjnych zawierał wyłącznie przykłady jednej klasy.",
        "Gdy zbiór danych zawiera tylko jedną cechę wejściową.",
    ),
    (
        79,
        "Czym jest metoda walidacji Leave-One-Out (LOOCV)?",
        "Szczególnym przypadkiem k-krotnej walidacji krzyżowej, w którym liczba podzbiorów k jest równa liczbie wszystkich obserwacji n (w każdej iteracji testuje się na jednym przykładzie).",
        "Metodą polegającą na trwałym usunięciu jednego losowego przykładu przed każdym treningiem.",
        "Podziałem zbioru danych na dokładnie dwa podzbiory po 50% obserwacji.",
        "Techniką przycinania pojedynczego liścia w drzewie decyzyjnym.",
    ),
    (
        79,
        "Dlaczego do ostatecznej oceny jakości wybranego i dostrojonego modelu potrzebny jest wydzielony zbiór testowy, nieużywany podczas walidacji krzyżowej?",
        "Ponieważ wielokrotny dobór hiperparametrów na podstawie wyników walidacji krzyżowej może prowadzić do pośredniego przeuczenia do podzbiorów walidacyjnych.",
        "Ponieważ walidacja krzyżowa nie potrafi obliczyć żadnej metryki błędu klasyfikacji.",
        "Ponieważ zbiór testowy służy do aktualizacji wag modelu po zakończeniu treningu.",
        "Ponieważ w walidacji krzyżowej model trenuje się wyłącznie na etykietach bez cech wejściowych.",
    ),
    (
        80,
        "Czym są wektory nośne (support vectors) w algorytmie SVM?",
        "Przykładami treningowymi leżącymi najbliżej hiperpłaszczyzny rozdzielającej (na granicach marginesu lub wewnątrz niego), które jednoznacznie wyznaczają jej położenie.",
        "Wszystkimi punktami zbioru treningowego leżącymi najdalej od granicy decyzyjnej.",
        "Wektorami własnymi macierzy kowariancji wyznaczonymi podczas redukcji wymiarowości.",
        "Środkami ciężkości poszczególnych klas w klasyfikatorze minimalno-odległościowym.",
    ),
    (
        80,
        "Jaką rolę pełni parametr regularyzacji C w miękkomarginesowym SVM (Soft-Margin SVM)?",
        "Kontroluje kompromis między maksymalizacją szerokości marginesu a karą za błędy klasyfikacji lub naruszenie marginesu przez punkty treningowe.",
        "Określa liczbę sąsiadów branych pod uwagę podczas głosowania większościowego.",
        "Wyznacza maksymalną głębokość drzewa decyzyjnego budowanego na wektorach nośnych.",
        "Określa liczbę klastrów w grupowaniu nienadzorowanym.",
    ),
    (
        80,
        "Które porównanie wrażliwości na skalę cech w algorytmach k-NN oraz SVM jest poprawne?",
        "Oba algorytmy są wrażliwe na skalę cech (k-NN przez obliczanie odległości, a SVM przez maksymalizację geometrycznego marginesu) i zwykle wymagają wcześniejszego skalowania danych.",
        "Żaden z tych algorytów nie zależy od skali cech wejściowych.",
        "Tylko k-NN wymaga skalowania danych, ponieważ SVM operuje wyłącznie na cechach kategorycznych.",
        "Tylko SVM wymaga skalowania danych, ponieważ k-NN ignoruje wartości liczbowe współrzędnych.",
    ),
    (
        81,
        "Co opisuje pojęcie entropii w kontekście budowy drzewa decyzyjnego?",
        "Miarę nieuporządkowania (niejednorodności) klas w danym węźle; entropia równa 0 oznacza węzeł całkowicie czysty (wszystkie przykłady należą do jednej klasy).",
        "Liczbę poziomów drzewa od korzenia do najgłębszego liścia.",
        "Średni czas potrzebny na sklasyfikowanie nowego przykładu w fazie predykcji.",
        "Liczbę cech usuniętych podczas przycinania drzewa.",
    ),
    (
        81,
        "Na czym polega przycinanie drzewa decyzyjnego (pruning)?",
        "Na usuwaniu poddrzew lub gałęzi wnoszących niewielką poprawę generalizacji, aby zmniejszyć złożoność drzewa i ograniczyć jego przeuczenie.",
        "Na dodawaniu losowych nowych cech do każdego liścia po zakończeniu uczenia.",
        "Na zamianie wszystkich węzłów wewnętrznych na klasyfikatory liniowe SVM.",
        "Na powielaniu tych samych przykładów treningowych w każdym poddrzewie.",
    ),
    (
        81,
        "Dlaczego w lesie losowym oprócz losowania próbek (bagging) losuje się również podzbiór cech przy każdym podziale węzła?",
        "Aby zmniejszyć korelację między poszczególnymi drzewami w lesie, zwłaszcza gdy w zbiorze danych występuje kilka bardzo silnych cech predykcyjnych.",
        "Aby każde drzewo w lesie miało dokładnie taką samą strukturę i zwracało identyczne predykcje.",
        "Aby wyeliminować konieczność obliczania indeksu Giniego lub entropii.",
        "Aby zmniejszyć liczbę drzew w lesie do dokładnie jednego drzewa.",
    ),
    (
        82,
        "Jaką rolę pełni wyraz wolny (bias) w modelu pojedynczego perceptronu?",
        "Pozwala na przesunięcie hiperpłaszczyzny decyzyjnej względem początku układu współrzędnych, dzięki czemu granica nie musi przechodzić przez punkt (0, 0, ..., 0).",
        "Służy wyłącznie do normalizacji danych wejściowych przed pomnożeniem przez wagi.",
        "Gwarantuje zbieżność algorytmu nawet dla zbiorów danych, które nie są liniowo separowalne.",
        "Zastępuje funkcję aktywacji w sieciach jednowarstwowych.",
    ),
    (
        82,
        "Co gwarantuje twierdzenie o zbieżności perceptronu (Novikoffa)?",
        "Jeśli zbiór danych treningowych jest liniowo separowalny, klasyczny algorytm uczenia perceptronu znajdzie hiperpłaszczyznę rozdzielającą w skończonej liczbie kroków.",
        "Algorytm perceptronu zawsze zbiega do zerowego błędu nawet dla danych nieliniowo separowalnych, takich jak XOR.",
        "Perceptron osiąga optymalną dokładność zawsze po dokładnie jednej epoce uczenia.",
        "Wagi perceptronu nigdy nie ulegają zmianie po pierwszym błędnie sklasyfikowanym przykładzie.",
    ),
    (
        82,
        "W jaki sposób można pokonać ograniczenie pojedynczego perceptronu i modelować funkcje nieliniowe (np. XOR)?",
        "Poprzez połączenie wielu neuronów w sieć wielowarstwową (MLP – Multi-Layer Perceptron) z nieliniowymi funkcjami aktywacji w warstwach ukrytych.",
        "Poprzez wielokrotne zwiększenie współczynnika uczenia w pojedynczym perceptronie.",
        "Poprzez usunięcie wyrazu wolnego (bias) z równania pojedynczego perceptronu.",
        "Poprzez zmianę kolejności przykładów w zbiorze treningowym przed każdym krokiem.",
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