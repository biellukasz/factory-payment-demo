# Specyfikacja: `AGENTS.md` dla agentów kodujących (issue #1)

| | |
|---|---|
| Repozytorium | `biellukasz/factory-payment-demo` |
| Issue | #1 „factory-test” |
| Plik docelowy | `AGENTS.md` w korzeniu repozytorium |
| Ten dokument | `docs/specs/issue-1.md` |
| Status | draft do zatwierdzenia |
| Rozmiar pracy | mała zmiana — jeden nowy plik dokumentacyjny, zero zmian w kodzie |

## Context

Issue #1 to jedno zdanie: **„stworz plik agents.md dla agentow kodujacych”**. Repozytorium nie zawiera dziś żadnego pliku z instrukcjami dla agentów — mimo że `README.md` opisuje projekt wprost jako *„A synthetic payment validation project for Agentic Software Factory exercises”*, czyli repo istnieje po to, żeby pracowali w nim agenci. Brak instrukcji oznacza, że każdy agent zgaduje: czy wolno dodać zależność, jaki jest kontrakt komunikatu błędu, jak uruchomić testy, czy `bool` jest poprawną kwotą.

Stan repozytorium, na którym opiera się ta specyfikacja (commit `aa2895a` — jedyny w historii):

- `payment_validator.py` (9 linii) — stała `SUPPORTED_CURRENCIES = frozenset({"PLN", "EUR"})` i funkcja `validate_payment(amount_minor: int, currency: str) -> None`; brak importów, czysta biblioteka standardowa.
- `test_payment_validator.py` (20 linii) — `unittest`, jeden `TestCase`, trzy metody, w tym pętle z `subTest`; błędy sprawdzane przez `assertRaisesRegex`, czyli **komunikaty `ValueError` są częścią kontraktu**.
- `README.md` (11 linii) — reguły domenowe (kwoty to dodatnie liczby całkowite w jednostkach mniejszych; wspierane waluty PLN i EUR) oraz jedyna znana komenda: `python3 -m unittest -v`.
- `.gitignore` — zawiera wyłącznie `__pycache__/`.
- Historia commitów — jeden commit: `feat: add payment validator and baseline tests` (styl Conventional Commits).
- **Czego nie ma:** CI (brak `.github/`), lintera, formattera, `pyproject.toml`, `setup.py`, `requirements.txt`, jakiejkolwiek konfiguracji narzędzi, podkatalogów, `LICENSE`, `CONTRIBUTING.md`, `CLAUDE.md`, `.cursorrules`.

Dwie obserwacje z kodu, które zmieniają treść pliku:

1. `validate_payment` celowo używa `type(amount_minor) is not int`, a nie `isinstance` — dzięki temu `True` (które jest `int`-em) jest odrzucane, co widać w `test_rejects_invalid_amount` (`for amount in (0, -1, 12.5, True)`). To nieoczywista reguła, którą naiwny agent „poprawi” i zepsuje test lub — gorzej — zmieni kontrakt. Musi być zapisana.
2. Kolejność sprawdzeń jest istotna: najpierw kwota, potem waluta, więc `validate_payment(0, "USD")` rzuca błąd o kwocie, nie o walucie. Kody walut są wrażliwe na wielkość liter (`"pln"` → `ValueError`, brak normalizacji).

Uwaga środowiskowa: środowisko, w którym powstała ta specyfikacja, **nie miało interpretera `python3`** (`python3: command not found`), więc komenda testowa nie została tu wykonana — została odczytana z `README.md` i z kodu testów. Weryfikacja przez uruchomienie jest kryterium akceptacji AC2 i należy do implementatora.

## Goals

- Jeden kanoniczny plik instrukcji w korzeniu repo, który agent przeczyta w mniej niż minutę i będzie umiał z niego poprawnie pracować.
- Wszystkie twierdzenia w pliku są prawdziwe, sprawdzalne w kodzie albo zweryfikowane uruchomieniem — zero deklaracji o narzędziach, których repo nie ma.
- Plik pokrywa pięć rzeczy, których agent nie zgadnie: czym jest ten projekt, jak uruchomić testy, jakie są reguły domenowe (w tym pułapka `bool` i kolejność walidacji), jakie są konwencje kodu/testów/commitów, oraz że nie dodajemy zależności.
- Plik jest krótki (budżet kontekstu agenta) i nie duplikuje `README.md` w sposób, który może się z czasem rozjechać.
- Zmiana jest wyłącznie dokumentacyjna: nie rusza kodu, testów ani nie wprowadza nowego toolchainu.

## Scope

**W zakresie:**

- Nowy plik `AGENTS.md` w korzeniu repozytorium (nazwa — patrz OQ1), z sekcjami: *Project*, *Commands*, *Layout*, *Domain rules*, *Conventions*, *Workflow*.
- Weryfikacja komendy testowej przez uruchomienie `python3 -m unittest -v` z korzenia repo.
- Weryfikacja każdego zdania o zachowaniu kodu przez odczyt `payment_validator.py` i `test_payment_validator.py`.
- Jeden commit zawierający zmianę (treść commita — patrz OQ7).

**Poza zakresem (non-goals):**

- Pliki specyficzne dla narzędzi: `CLAUDE.md`, `.cursorrules`, `.github/copilot-instructions.md`.
- Zagnieżdżone `AGENTS.md` w podkatalogach (repo nie ma podkatalogów — nie ma czego rozdzielać).
- Zmiany w `payment_validator.py`, `test_payment_validator.py`, `README.md` (poza ewentualną jedną linią z linkiem — OQ3).
- Dodawanie CI, lintera, formattera, `pyproject.toml`, `requirements.txt`, `CONTRIBUTING.md`, `LICENSE`, szablonów PR/issue.

**Anti-goals (co czyni tę zmianę złą, nawet jeśli formalnie „działa”):**

- Plik deklaruje narzędzia, których nie ma (`make lint`, `pytest`, `ruff`, `mypy`, CI) — agent zacznie ich szukać albo je instalować.
- Plik deklaruje wersję Pythona, której repo nigdzie nie potwierdza.
- Plik ma 300 linii, powtarza README i staje się drugim źródłem prawdy, które z czasem się rozjedzie.
- Plik zawiera ścieżki absolutne, sekrety, dane osobowe autora albo wygenerowane „na zapas” sekcje (licencja, code of conduct), których repo nie ma.
- Plik jest napisany tak ogólnie („pisz czysty kod”), że nie mówi niczego o tym konkretnym repo.

### Rozważane podejścia (Approaches)

**A. Pojedynczy `AGENTS.md` w korzeniu (rekomendowane).** Jedna nazwa, jedno miejsce, treść ograniczona do ~50–80 linii. Standard rozpoznawany przez agentów kodujących, zero duplikacji, łatwo utrzymać. Pasuje do repo z czterema plikami.

**B. `AGENTS.md` + pliki per narzędzie (`CLAUDE.md`, `.cursorrules`, `.github/copilot-instructions.md`).** Działa dla wielu klientów, ale wymaga utrzymywania trzech–czterech kopii tej samej treści, które z czasem się rozjadą. W repo będącym ćwiczeniem z fabryki agentów to koszt bez wartości. Odrzucone.

**C. `AGENTS.md` + zagnieżdżone pliki w podkatalogach.** Ma sens, gdy repo ma moduły o różnych konwencjach. Tutaj są cztery pliki w korzeniu — nie ma czego rozdzielać. Odrzucone.

Wybrane podejście: **A**.

### Proponowany kształt `AGENTS.md` (szkic referencyjny)

Treść w języku angielskim (rekomendacja z OQ2) — punkt wyjścia dla implementatora, nie tekst do przepisania bez sprawdzenia:

```markdown
# AGENTS.md

Instructions for coding agents working in this repository.

## Project

Synthetic payment-validation demo used in Agentic Software Factory exercises.
Pure standard-library Python 3: no third-party dependencies, no build step.

## Commands

- Run the test suite from the repository root: `python3 -m unittest -v`
- There is no linter, formatter, or CI configured. Do not add one unless the
  issue explicitly asks for it.

## Layout

- `payment_validator.py` — domain rules: `SUPPORTED_CURRENCIES`, `validate_payment`
- `test_payment_validator.py` — `unittest` suite for the module above
- `README.md` — domain summary and the test command

## Domain rules

- `SUPPORTED_CURRENCIES` is `{"PLN", "EUR"}`. Currency codes are case-sensitive
  and are not normalized.
- Amounts are integers in minor units and must be greater than zero. Rejects
  `0`, negatives, floats, and `bool` (the check is `type(amount_minor) is int`
  on purpose — do not relax it to `isinstance`).
- Invalid input raises `ValueError`. `validate_payment` returns `None` on success.
- The amount is validated before the currency, so `validate_payment(0, "USD")`
  reports the amount, not the currency.

## Conventions

- Standard library only. Do not add dependencies.
- Keep public functions type-annotated.
- `ValueError` messages are part of the contract: tests assert on them with
  `assertRaisesRegex`. Change the message and the test together.
- Tests live in `test_<module>.py` next to the code, use `unittest`, and
  parametrize with `subTest`.
- Adding a currency means updating `SUPPORTED_CURRENCIES`, the tests, and the
  README in the same change.
- Commit messages follow Conventional Commits (`feat:`, `fix:`, `docs:`).
- `__pycache__/` is ignored; never commit it.

## Workflow

- Change only what the issue asks for; keep the diff minimal.
- Run `python3 -m unittest -v` before finishing and report what you ran.
```

## Acceptance criteria

- [ ] **AC1** — W korzeniu repozytorium istnieje plik `AGENTS.md` (dokładna nazwa wg OQ1), dodany w jednym commicie, bez żadnych zmian w plikach `.py`.
- [ ] **AC2** — `python3 -m unittest -v` uruchomione z korzenia repo przechodzi (3 testy, 0 błędów, 0 pominiętych), a implementator odnotował wynik w opisie commita/PR; jeśli interpreter jest niedostępny, fakt ten jest odnotowany zamiast zmyślonego wyniku.
- [ ] **AC3** — Plik nie zawiera ani jednej komendy, ścieżki ani narzędzia, którego nie ma w repozytorium; w szczególności nie wspomina o linterze, formatterze, CI ani `pytest` inaczej niż jako o czymś, czego nie ma.
- [ ] **AC4** — Każde twierdzenie o zachowaniu kodu zgadza się z `payment_validator.py`: zbiór walut `{"PLN", "EUR"}`, dodatnia liczba całkowita w jednostkach mniejszych, odrzucane `0` / `-1` / `12.5` / `True`, `ValueError` przy nieznanej walucie, walidacja kwoty przed walutą, zwracane `None`.
- [ ] **AC5** — Plik zawiera wszystkie bloki treści: czym jest projekt, komenda testowa, układ plików, reguły domenowe z pułapką `bool`, konwencje (stdlib only, stabilność komunikatu `ValueError`, `unittest` + `subTest`, Conventional Commits, `__pycache__/`).
- [ ] **AC6** — Plik ma najwyżej 80 linii i mieści się w jednym ekranie tekstu.
- [ ] **AC7** — Plik jest w języku wybranym w OQ2, bez mieszania języków w obrębie sekcji.
- [ ] **AC8** — Plik nie zawiera ścieżek absolutnych, sekretów, danych osobowych ani deklaracji wersji Pythona (patrz OQ5).
- [ ] **AC9** — `git status --short` po zmianie pokazuje wyłącznie pliki dozwolone przez OQ3/OQ4; `__pycache__/` pozostaje nieśledzone.
- [ ] **AC10** — Plik jest poprawnym Markdownem: nagłówki tworzą spójną hierarchię, bloki kodu mają język, żadnych niedomkniętych linków ani odwołań do nieistniejących plików.

## Boundary cases

- **Plik już istnieje.** Jeśli przed implementacją w repo pojawi się `agents.md` albo `AGENTS.md`, należy go rozszerzyć, a nie tworzyć drugiego pliku obok.
- **System plików bez rozróżniania wielkości liter** (macOS, Windows): `agents.md` i `AGENTS.md` to ten sam plik; `git mv` zmieni tylko wielkość liter i git może pokazać to jako rename. Nie dodawać obu wariantów.
- **Brak `python3` w środowisku agenta.** Zweryfikować komendę testową przed zapisaniem jej w pliku; jeśli uruchomienie jest niemożliwe, plik nadal podaje `python3 -m unittest -v` (bo to komenda z `README.md`), ale nie wolno dopisywać wersji ani flag, których nikt nie sprawdził.
- **Pułapka `bool`.** `True` jest `int`-em; gdyby agent „ulepszył” `type(amount_minor) is not int` na `isinstance(amount_minor, int)`, `test_rejects_invalid_amount` przestanie przechodzić dla `True`. Plik musi tę pułapkę opisać, żeby zapobiec zmianie, która wygląda na porządek.
- **Kolejność walidacji.** `validate_payment(0, "USD")` zgłasza kwotę, nie walutę. Nie dokumentować i nie „naprawiać” kolejności — to nie jest temat tego issue.
- **Wielkość liter walut.** `"pln"` jest odrzucane. Plik mówi to wprost; nie wolno opisywać normalizacji, której kod nie robi.
- **Nowa waluta w przyszłości.** Plik musi mówić, że wymaga to zmiany `SUPPORTED_CURRENCIES`, testów i `README.md` w jednym commicie — inaczej README i kod się rozjadą.
- **Dwa źródła prawdy.** `README.md` już podaje komendę testową. Jeśli plik ma być jedynym źródłem, trzeba usunąć ją z README; jeśli nie (rekomendacja), plik cytuje ją dosłownie identycznie, co do znaku.
- **Jednozdaniowe issue.** Issue nie podaje kryteriów ani celu. Ta specyfikacja jest ich rozwinięciem; jeśli właściciel repo ma inną wizję, rozstrzygają to OQ1–OQ3, a nie improwizacja implementatora.
- **Brak `LICENSE`.** Plik nie może zawierać nagłówka licencyjnego ani informacji „all rights reserved” — nie ma podstawy prawnej w repo.
- **Plik nie może udawać specyfikacji.** `AGENTS.md` opisuje reguły, nie plan rozwoju; bez TODO i roadmapy, bo staną się zobowiązaniem dla każdego przyszłego agenta.
- **Przyszłe pliki w podkatalogach.** Jeśli repo kiedykolwiek dostanie moduły o różnych konwencjach, zagnieżdżone `AGENTS.md` są osobnym issue — nie tworzyć ich teraz „na zapas”.

## Open questions

1. **Nazwa pliku.** (a) `AGENTS.md` — konwencja rozpoznawana przez narzędzia agentowe, wyróżniana przez GitHuba; (b) `agents.md` — dosłownie jak w issue, ale część klientów na Linuksie nie znajdzie pliku. **Rekomendacja: (a) `AGENTS.md` w korzeniu**, z jednym zdaniem w commicie/PR wyjaśniającym różnicę względem zapisu w issue.
2. **Język treści.** (a) angielski — README, kod, testy i komunikat commita są po angielsku, a instrukcje dla modeli działają przewidywalniej w jednym języku; (b) polski — zgodnie z językiem issue, ale w repo nie ma ani jednego polskiego zdania; (c) dwujęzyczny — podwaja długość pliku i ryzyko rozjechania. **Rekomendacja: (a) angielski.** Sama ta specyfikacja pozostaje po polsku, bo takie jest issue.
3. **Link z `README.md`.** (a) dodać jedną linię `Agents: see AGENTS.md` — odkrywalność dla ludzi, koszt jednej linii; (b) nie ruszać README — czystszy diff, plik i tak jest w korzeniu. **Rekomendacja: (a)**, jeśli właściciel akceptuje dotknięcie README w tym samym commicie.
4. **Czy ta specyfikacja (`docs/specs/issue-1.md`) wchodzi do tego samego PR-a?** (a) tak, jako dokumentacja decyzji obok `AGENTS.md`; (b) nie, PR zawiera tylko `AGENTS.md`. **Rekomendacja: (a)**, o ile proces fabryki tego nie zabrania.
5. **Wersja Pythona.** (a) pisać tylko „Python 3”, bez pinu — repo nie zawiera żadnego sygnału wersji; (b) dopisać pin (np. `3.11+`) na podstawie środowiska, w którym testy przeszły. **Rekomendacja: (a)** — pin niepotwierdzony w repo to przyszły fałszywy wymóg.
6. **Zakres plików.** (a) tylko pojedynczy `AGENTS.md`; (b) dodatkowo `CLAUDE.md` / `.cursorrules` jako dowiązania lub kopie. **Rekomendacja: (a)**, zgodnie z odrzuceniem podejścia B; ewentualne warianty (b) to osobne issue.
7. **Treść commita.** (a) `docs: add AGENTS.md for coding agents`; (b) `chore: add AGENTS.md`. **Rekomendacja: (a)** — zmiana jest czysto dokumentacyjna, a `docs:` jest zgodne z Conventional Commits obecną w historii repo.
8. **Czy `AGENTS.md` ma deklarować brak CI/lintera wprost?** (a) tak, jednym zdaniem w *Commands* — zapobiega dodawaniu narzędzi „przy okazji”; (b) nie, milczeć na ten temat. **Rekomendacja: (a)** — to najczęstszy sposób, w jaki agent psuje małe repo.
