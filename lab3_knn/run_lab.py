from pathlib import Path

import nbformat
from nbclient import NotebookClient


def main() -> int:
    notebook_path = Path(__file__).resolve().parent / "lab3_knn.ipynb"
    if not notebook_path.exists():
        print(f"Не найден файл: {notebook_path}")
        return 1

    if not (notebook_path.parent / "glass.csv").exists():
        print("Не найден glass.csv рядом с ноутбуком.")
        return 1

    print(f"Запуск: {notebook_path}")
    notebook = nbformat.read(notebook_path, as_version=4)
    client = NotebookClient(
        notebook,
        timeout=600,
        kernel_name="python3",
        resources={"metadata": {"path": str(notebook_path.parent)}},
    )

    try:
        client.execute()
    except Exception as error:
        print(f"Ошибка выполнения: {error}")
        return 1

    nbformat.write(notebook, notebook_path)
    print("Готово. Результаты сохранены в lab3_knn.ipynb")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
