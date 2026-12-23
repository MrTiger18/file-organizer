from pathlib import Path

folder = Path(r"D:\Projects\Python\test_folder")

for sub in folder.iterdir():
    if sub.is_dir():
        for file in sub.iterdir():
            old_path = folder / file.name
            if old_path.exists():
                print("skipped:", file.name)
            else:
                file.rename(old_path)
                print("Returned:", file.name)