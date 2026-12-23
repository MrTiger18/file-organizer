from pathlib import Path

folder = Path(r"D:\Projects\Python\test_folder")
count = 0

for file in folder.iterdir():
    if file.is_file():
        print("Name", file.stem, "Type", file.suffix[1:])
        target = folder / file.suffix[1:]
        target.mkdir(exist_ok=True)
        new_path = target / file.name
        if new_path.exists():
            print("skipped:", file.name)
        else:
            file.rename(new_path)
            count = count + 1
            print("moved:", file.name)


print("Total:", count)
