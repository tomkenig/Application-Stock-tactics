'''
Name: tactic_generator.py
Desc: Runs tests on tactics data
Version: 1.02.20251128.2012
Author: token
'''

# Stock tactics v0.02dev
# DONE: todo: v0.02: add worker file with retry
# DONE: todo: v0.02: create view on DB - tactics after analysis with all needed m&d
# todo: v0.02: error log catch
# todo: v0.02: test 4 workers in the same time
# todo: v0.02: add service hours for ie: old tactics delete. In worker and global conf. (!time zones)
# todo: v0.02: test, test and test
# todo: v0.02: add sql's to repo
# todo: v0.02: fix worker name: for home.pl:" defaultValue as hostname
# todo: v0.02: stock fee sucks, it is based on expected yield, not on price on price when sell (fe:
#  yield not reach, but sold after x periods)
# todo: v0.02: better woprkers queue - worker wait, when other worker are updating record status pool omn start
# todo: v0.02: how many workers are optimal number for current machine - can bee calculated as done similar operations/second,
# todo: v0.02: application performance: less print and others
# todo: v0.02: BUG: same tactics generated in same time < need to be fix immediately. Only one worker can generate tactics list in one time
# todo: v0.02: New worker idea: run every 5 minutes. If process active, then exit. Process active - there are any record updated in tactics in last 5 min.
# maybee worker keep-alive is a good idea
# todo: v0.02: add new indicator :earn per signal
# todo: v0.02: round results in result string - less space
# todo: v0.02: RSI test sux - values are x 100
# todo: v0.02: when there is a flock, maybe worker... is not neccesary?

from concurrent.futures import ProcessPoolExecutor, as_completed
import os
import sys
import subprocess
from pathlib import Path

# Konfiguracja ścieżek
SCRIPT_PATH = Path(__file__).parent / "measures_and_dimensions.py"  # dostosuj, jeśli plik jest gdzie indziej
WORK_DIR = SCRIPT_PATH.parent

def worker(task_id):
    print(f"[PID={os.getpid()}] Start zadania {task_id}")

    # Użyj dokładnego interpretera, w którym uruchamiasz ten skrypt (działa w venv i na Windows/Linux/Mac)
    python_exe = sys.executable

    # Jeśli potrzebujesz parametrów do skryptu, dopisz je na końcu listy (np. str(task_id))
    cmd = [python_exe, str(SCRIPT_PATH)]
    try:
        # Przechwyć stdout/stderr i ustaw katalog roboczy
        result = subprocess.run(
            cmd,
            cwd=str(WORK_DIR),
            capture_output=True,
            text=True,
            check=True,           # rzuci wyjątek przy niezerowym kodzie wyjścia
            timeout=None          # ewentualnie ustaw limit czasu
        )
        # Loguj wyjście skryptu (opcjonalnie)
        if result.stdout:
            print(f"[PID={os.getpid()}] STDOUT:\n{result.stdout}")
        if result.stderr:
            print(f"[PID={os.getpid()}] STDERR:\n{result.stderr}")
    except subprocess.CalledProcessError as e:
        # Kompletna informacja o błędzie, żeby od razu widzieć problem
        print(f"[PID={os.getpid()}] Błąd uruchomienia: kod={e.returncode}")
        if e.stdout:
            print(f"STDOUT:\n{e.stdout}")
        if e.stderr:
            print(f"STDERR:\n{e.stderr}")
        # Przekaż błąd dalej, aby as_completed/future.result() go nie ukryło
        raise
    except FileNotFoundError:
        print(f"[PID={os.getpid()}] Nie znaleziono pliku: {SCRIPT_PATH}")
        raise

    print(f"[PID={os.getpid()}] Koniec zadania {task_id}")
    return f"Wynik {task_id}"

if __name__ == "__main__":
    tasks = range(99999)                # lista zadań
    max_workers = os.cpu_count()   # maksymalna równoległość = liczba rdzeni

    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(worker, t) for t in tasks]

        for future in as_completed(futures):
            # future.result() podniesie wyjątek, jeśli worker zgłosił błąd — dzięki temu widzisz go od razu
            result = future.result()
            print("Zakończono:", result)




   # i = 0
   # while i < 99999:
   #     try:
   #         print("You can quit in the next 5 seconds...")
   #         time.sleep(5)
   #         exec(open("measures_and_dimensions.py").read())
   #         i += 1
   #         print(i)
   #     except:
   #         print("waiting...")
   #         print("New tactics will be generated")
    #        time.sleep(5)
    #        exec(open("tactic_generator.py").read())
    #        continue
    #    # i=i+1
