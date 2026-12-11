mlops-projekt
99494







(.venv) C:\Users\Szymon\Desktop\Pliki\2_sem_m\archutekturaChmurowa\mlops-projekt>powershell -Command "Measure-Command {pip install numpy scikit-learn }"

[notice] A new release of pip is available: 25.3 -> 26.2.1
[notice] To update, run: python.exe -m pip install --upgrade pip


Days              : 0
Hours             : 0
Minutes           : 1
Seconds           : 24
Milliseconds      : 508
Ticks             : 845081403
TotalDays         : 0,000978103475694444
TotalHours        : 0,0234744834166667
TotalMinutes      : 1,408469005
TotalSeconds      : 84,5081403
TotalMilliseconds : 84508,1403




uv czas


C:\Users\Szymon\Desktop\Pliki\2_sem_m\archutekturaChmurowa\mlops-projekt>powershell -Command "Measure-Command {uv pip install -r requirements.txt }"
Resolved 7 packages in 514ms
Installed 7 packages in 1.76s
 + cloudpickle==3.1.2
 + joblib==1.6.0
 + narwhals==2.26.0
 + numpy==2.5.3
 + scikit-learn==1.9.1
 + scipy==1.18.1
 + threadpoolctl==3.7.0


Days              : 0
Hours             : 0
Minutes           : 0
Seconds           : 3
Milliseconds      : 444
Ticks             : 34444908
TotalDays         : 3,98667916666667E-05
TotalHours        : 0,000956803
TotalMinutes      : 0,05740818
TotalSeconds      : 3,4444908
TotalMilliseconds : 3444,4908





Lab 6

projekt-api:0.1 (jednoetapowy): 1.11 GB
projekt-api:0.2 (wieloetapowy): 895 MB

Różnica to około 210 MB, głównie pamięć podręczna pip.
W wersji jednoetapowej pip install zostawia ją w warstwie obrazu.
W wersji wieloetapowej pakiety instalowane są z --no-cache-dir w osobnym etapie, a do finalnego obrazu kopiowane są tylko gotowe pakiety.


Lab 8

feature/pipeline-ci -> develop -> main (v1.0.0)
feature/endpoint-wersja -> develop
main (v1.0.0) -> hotfix/history-limit -> main (v1.0.1)
hotfix/history-limit -> develop

Hotfix jest robiony od main, bo tam jest wydany kod. Na develop było już /wersja, które nie było jeszcze gotowe do wydania i weszłoby do v1.0.1 razem z poprawką.

Bez scalenia hotfixa do develop błąd dalej byłby na develop i dalsza praca szłaby na zepsutym kodzie. Przy następnym wydaniu trzeba by o tej poprawce pamiętać, a jeśli ktoś zmieniłby w tym czasie /history, wyszedłby konflikt albo błąd wróciłby do main.


Lab 9

[![CD](https://github.com/SzymonBeczkowski1/mlops-projekt/actions/workflows/cd.yml/badge.svg)](https://github.com/SzymonBeczkowski1/mlops-projekt/actions/workflows/cd.yml)

docker pull szymonb1/projekt-api:1.2.0
docker run -p 8000:8000 -e MLFLOW_URI=http://host.docker.internal:5000 szymonb1/projekt-api:1.2.0

Wymaga działającego MLflow (docker compose up mlflow).

feature/endpoint-cechy -> develop -> release/1.2.0 -> main (v1.2.0) -> develop

Bez scalenia release do develop podbicie wersji i README zostałyby tylko na main i zniknęłyby przy następnym wydaniu.

Na produkcję 1.2.0, bo się nie zmienia. latest i 1.2 się przesuwają.

Od scalenia do obrazu w rejestrze: 74 s przed zmianą, 107 s po (publikacja czeka na lint i testy).

needs zamiast workflow_run, bo wszystko jest w jednym runie i publikacja po prostu się nie uruchomi, jak testy padną. workflow_run odpala się też po nieudanym CI, trzeba by to osobno sprawdzać, i działa tylko z pliku na main.

Testy idą teraz dwa razy (CI i CD) i obraz jest ok. 30 s później, ale warto, bo do rejestru nie trafi obraz z kodu, który nie przeszedł testów.
