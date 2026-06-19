# Generator i analiza rozpadów pozytonium

## Opis projektu

Projekt implementuje prosty generator Monte Carlo rozpadów pozytonium oraz narzędzia do analizy wygenerowanych danych.

Symulowane są dwa kanały rozpadu:

- parapozytonium p-Ps → 2γ,
- ortopozytonium o-Ps → 3γ.

Generator tworzy próbkę zdarzeń spełniających warunki zachowania energii i pędu, zapisuje informacje o produktach rozpadu do plików TSV, a następnie umożliwia ich analizę i wizualizację.

---
# Wymagania

Projekt wymaga następujących bibliotek:

```text
numpy
scipy
matplotlib
```

Instalacja w systemach Debian/Ubuntu:

```bash
sudo apt install python3-numpy python3-scipy python3-matplotlib
```

lub przy użyciu pip:

```bash
pip install numpy scipy matplotlib
```

---

# Struktura projektu

Projekt składa się z trzech głównych plików:

```text
Ps_generator.py
Simulation.py
Analysis_3gamma.py
```

## `Ps_generator.py`

Moduł odpowiedzialny za generację zdarzeń.

### Stałe fizyczne

```python
Mps = 1022.0  # keV
me = 511.0    # keV
```

gdzie:

- `Mps` – masa pozytonium,
- `me` – masa elektronu.

### Funkcja `matrix_element()`

```python
matrix_element(E1, E2, E3)
```

Oblicza element macierzowy rozpadu ortopozytonium. Wartość funkcji jest proporcjonalna do prawdopodobieństwa wystąpienia rozpadu do fotonów o danych energiach E1, E2, E3.

### Funkcja `calculate_angles()`

```python
calculate_angles(p1, p2, p3)
```

Oblicza kąty pomiędzy trzema fotonami na podstawie ich energii.

Zwracane są kąty:

- θ₁₂,
- θ₂₃,
- θ₃₁.

Jeżeli konfiguracja jest niefizyczna, funkcja zwraca:

```text
-1, -1, -1
```

### Funkcja `rnd_unit_vector()`

Generuje losowy wektor jednostkowy.

### Funkcja `random_point()`

Generuje losowy punkt anihilacji w objętości kuli o promieniu:

```python
R_sphere = 1.0  # cm
```

Rozkład punktów jest jednorodny w objętości.

### Funkcja `generate_pPs_decay()`

Generuje rozpad:

```text
p-Ps → 2γ
```
i zapisuje jego wynik do pliku.

Własności:

- energie fotonów:
  
  ```text
  E1 = E2 = 511 keV
  ```

- fotony emitowane są przeciwnie do siebie,
- generowany jest losowy punkt anihilacji w kuli.

### Funkcja `generate_oPs_decay()`

Generuje rozpad:

```text
o-Ps → 3γ
```

Procedura:

1. Losowanie energii fotonów.
2. Wyznaczenie geometrii rozpadu.
3. Odrzucenie konfiguracji niefizycznych.
4. Akceptacja zdarzenia metodą Hit-or-Miss na podstawie elementu macierzowego.
5. Losowa rotacja układu rozpadu w przestrzeni 3D.
6. Losowanie punktu anihilacji w kuli.
7. Zapis do pliku.

---

## `Simulation.py`

Skrypt odpowiedzialny za wygenerowanie próbki Monte Carlo.

### Parametry

```python
N_pPs # liczba generowanych rozpadów pPs
N_oPs # liczba generowanych rozpadów oPs
```

### Dane wyjściowe

Tworzone są dwa pliki:

```text
pps_decay.tsv
ops_decay.tsv
```

zawierające informacje o wszystkich wygenerowanych zdarzeniach.

Każdy wiersz odpowiada jednemu zdarzeniu.

Nagłówek:

```text
E1 E2 E3 - energie fotonów
p1_X p1_Y p1_Z - wektor pędu fotonu 1
p2_X p2_Y p2_Z - wektor pędu fotonu 2
p3_X p3_Y p3_Z - wektor pędu fotonu 3
t12 t23 t31 - kąty pomiędzy wektorami pędów fotonów
ann_X ann_Y ann_Z - współrzędne punktu anihilacji.
```
---

## `Analysis_3gamma.py`

Skrypt służący do analizy danych zapisanych w pliku:

```text
ops_decay.tsv
```

### Wczytanie danych

Dane są ładowane za pomocą:

```python
numpy.genfromtxt()
```

---

# Generowane wykresy

## Histogramy energii fotonów

Na jednym wykresie przedstawiane są rozkłady:

- E₁,
- E₂,
- E₃.

Pozwalają one analizować rozkład energii produktów rozpadu.

---

## Wykresy Dalitza – energie

Tworzone są histogramy 2D:

- E₁ vs E₂,
- E₂ vs E₃,
- E₃ vs E₁.

Pozwalają one analizować przestrzeń fazową rozpadu trójfotonowego.

---

## Wykresy Dalitza – kąty

Tworzone są histogramy 2D:

- θ₁₂ vs θ₂₃,
- θ₂₃ vs θ₃₁,
- θ₃₁ vs θ₁₂.

Pozwalają badać korelacje kątowe pomiędzy fotonami.

---

## Punkty anihilacji

Generowana jest trójwymiarowa wizualizacja punktów:

```text
(ann_X, ann_Y, ann_Z)
```

umożliwiająca sprawdzenie poprawności losowania punktów w objętości kuli.

---

# Uruchomienie

Generacja danych:

```bash
python3 Simulation.py
```

Analiza i wizualizacja rozpadów o-Ps:

```bash
python3 Analysis_3gamma.py
```
---

# Materiały dołączone do projektu

W folderze projektu znajdują się również przykładowe wyniki działania programu:

- `sample_ops_decay.tsv` – plik zawierający 10 000 wygenerowanych rozpadów ortopozytonium (o-Ps → 3γ),
- `sample_pps_decay.tsv` – plik zawierający 10 000 wygenerowanych rozpadów parapozytonium (p-Ps → 2γ),
- zestaw wykresów wygenerowanych przez skrypt `Analysis_3gamma.py` dla próbki 1 000 000 rozpadów o-Ps.

Dołączone wykresy obejmują:

- Energies.png - histogramy energii fotonów `E1`, `E2` i `E3`,
- Dalitz_Energy.png - wykresy Dalitza w przestrzeni energii:
  - `E1 vs E2`,
  - `E2 vs E3`,
  - `E3 vs E1`,
- Dalitz_Angle.png - wykresy diagramy Dalitza w przestrzeni kątów:
  - `θ12 vs θ23`,
  - `θ23 vs θ31`,
  - `θ31 vs θ12`,
- Annihilation_points.png - trójwymiarową wizualizację punktów anihilacji.

Pliki te stanowią przykładowe wyniki działania generatora i mogą zostać wykorzystane do weryfikacji poprawności generacji zdarzeń oraz analizy własności kinematycznych rozpadów pozytonium.
