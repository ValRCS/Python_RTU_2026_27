from contextlib import closing
from pathlib import Path
import argparse
import sqlite3
from database_tools import connect,create_tables,add_task,list_tasks,finish_task,delete_task,statistics

def main():
    parser = argparse.ArgumentParser(description="Personīgais uzdevumu pārvaldnieks")
    parser.add_argument("--db", type=Path, default=Path("tasks.db"))
    args = parser.parse_args()
    with closing(connect(args.db)) as db:
        create_tables(db)
        while True:
            print("\n1. Apskatīt  2. Pievienot  3. Pabeigt  4. Dzēst  5. Statistika  0. Iziet")
            try:
                choice = input("Izvēle: ").strip()
                if choice == "0":
                    break
                if choice == "1":
                    for row in list_tasks(db):
                        print(row)
                elif choice == "2":
                    with db:
                        print("ID:", add_task(db,input("Nosaukums: ")))
                elif choice in ("3","4"):
                    task_id = int(input("ID: "))
                    with db:
                        count = finish_task(db,task_id) if choice == "3" else delete_task(db,task_id)
                    print("Mainīti ieraksti:", count)
                elif choice == "5":
                    print(statistics(db))
                else:
                    print("Nezināma izvēle")
            except (ValueError, sqlite3.Error) as error:
                print("Kļūda:", error)
            except (EOFError, KeyboardInterrupt):
                print("\nBeidzam darbu.")
                break

if __name__ == "__main__":
    main()
