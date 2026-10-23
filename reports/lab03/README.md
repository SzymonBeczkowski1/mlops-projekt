## Ćwiczenie 3 - ręczne logowanie

Run model-bazowy w eksperymencie lab3-reczne-logowanie: accuracy 0.9580, f1_macro 0.9547. W artefaktach jest macierz pomyłek.

## Ćwiczenie 4 - integracja Optuny z MLflow

30 prób w eksperymencie lab3-optuna-mlflow. Najlepsza dokładność CV 0.9624 dla n_estimators=261, max_depth=12, min_samples_split=2. Porównanie 5 najlepszych runów jest na zrzucie porownanie.png. Najlepsze runy mają min_samples_split 2-4, a max_depth od 7 do 14, więc głębokość ma mały wpływ, tak samo jak na wykresie ważności z lab 2.

## Ćwiczenie 5 - rejestracja modelu

Model zarejestrowany jako klasyfikator-nowotworu w wersji 1. Do log_model trzeba było dodać skops_trusted_types=["sklearn.tree._tree.Tree"], bo bez tego MLflow 3.14 nie zapisuje lasu losowego.

## Ćwiczenie 6 - alias i ładowanie modelu

Alias champion ustawiony na wersji 1 w UI. predict_from_registry.py zwraca dla 10 pierwszych próbek [0 0 0 0 0 0 0 0 0 0].

## Ćwiczenie samodzielne 1

Wersja 2 to regresja logistyczna ze StandardScaler. Wersja 1: accuracy 0.9580, f1_macro 0.9547. Wersja 2: accuracy 0.9860, f1_macro 0.9850. compare_versions.py przepiął alias champion na wersję 2.

## Ćwiczenie samodzielne 2

Run nadrzędny badanie-optuna ma 30 runów zagnieżdżonych, best_cv_accuracy 0.9601 i najlepsze parametry n_estimators=283, max_depth=9, min_samples_split=7. Zagnieżdżone runy grupują próby jednego badania pod jednym wierszem, więc przy kilku badaniach w jednym eksperymencie próby się nie mieszają, a najlepszy wynik każdego badania widać od razu w runie nadrzędnym.
