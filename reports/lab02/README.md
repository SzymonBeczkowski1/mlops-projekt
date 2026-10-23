## Ćwiczenie 2 - model bazowy

Dokładność CV 0.9538 (odch. std. 0.0235), dokładność testowa 0.9561.

## Ćwiczenie 3-4 - optymalizacja

50 prób. Najlepsza dokładność CV 0.9604 dla n_estimators=195, max_depth=11, min_samples_split=2. Dokładność testowa 0.9561.

## Ćwiczenie 5 - pruning

40 prób: 15 ukończonych, 25 przyciętych. Najlepsza dokładność walidacyjna 0.9649.

## Ćwiczenie 6 - wizualizacje

Najlepszy wynik pojawił się w próbie 11 i potem się nie zmieniał, a najważniejszy parametr to min_samples_split.

## Ćwiczenie samodzielne 1

Dodane min_samples_leaf, max_features, criterion i bootstrap, trzy ostatnie przez suggest_categorical. max_samples jest losowane tylko przy bootstrap=True.

## Ćwiczenie samodzielne 2

Model bazowy: CV 0.9538, test 0.9561. Strojony, 3 parametry: CV 0.9604, test 0.9561. Strojony, rozszerzona przestrzeń: CV 0.9670, test 0.9561.

Strojenie poprawiło wynik CV o 1.3 p.p., ale na teście nie ma różnicy, wszystkie modele mają 109/114 poprawnych. Wynik CV strojonego modelu jest wyższy od testowego, więc jest lekkie dopasowanie do walidacji, ale różnica to tylko ok. 1 próbka testowa.

## Ćwiczenie samodzielne 3

Historia optymalizacji (figures/rf_extended_history.html) pokazuje wynik każdej próby i najlepszy wynik do danego momentu. Najlepszy wynik poprawiał się do próby 23, a przez kolejne 26 prób już się nie zmienił, więc 50 prób wystarczyło.

Ważność hiperparametrów (figures/rf_extended_importances.html) pokazuje, jak mocno każdy parametr wpływa na wynik. Zdecydowanie najważniejszy jest max_features (0.80), a pozostałe parametry mają bardzo mały wpływ, więc w kolejnych eksperymentach można je ustalić na stałe.
