from cli import run_cli
from config import DB_PATH
from database import StudentDatabase


def main() -> None:
    db = StudentDatabase(DB_PATH)
    run_cli(db)


if __name__ == "__main__":
    main()
