from pathlib import Path

def inspect_directory(directory_path):
    directory = Path(directory_path)
    if not directory.exists(): ##if the path exists
        return False
    if not directory.is_dir(): ##if it's a directory
        return False
    file_count = 0
    directory_count = 0
    total_size = 0
    file_details = []
    for item in directory.rglob("*"): ##searches through the directory and all its subdirectories.
        if ".git" in item.parts:
            continue #skips item
        if item.is_file():
            total_size += item.stat().st_size
            file_count += 1
            details = {
                    "name": item.stem,
                    "extension": item.suffix,
                    "size": item.stat().st_size,
            }
            file_details.append(details)
        if item.is_dir():
            directory_count += 1

    report = {
        "file_count": file_count,
        "directory_count": directory_count,
        "total_size": total_size,
        "file_details": file_details
    }
    return report

def format_size(size):
    if size < 1024:
        return f"{size} B"
    else:
        kb_size = size / 1024
        if kb_size >= 1024:
            mb_size = kb_size / 1024
            if mb_size >= 1024:
                gb_size = mb_size / 1024
                return f"{gb_size:.2f} GB"
            return f"{mb_size:.2f} MB"
        else:
            return f"{kb_size:.2f} KB"  # .2f is 2 dec places & float


def display_report(report):
    title = "Workspace Inspector"
    print("=" * (len(title) + 18))
    print(title)
    print("=" * (len(title) + 18))
    print(" ")
    print("Directory Summay")
    print("-" * len(title))
    print(f"Files Found: {report['file_count']}")
    print(f"Directories Found: {report['directory_count']}")
    print(f"Total Size: {format_size(report['total_size'])}")
    print("\nFile Details")
    print("-" * 35)
    print(f"{"Filename":<25}{"Size":<10}")
    print("-" * 35)
    if not report["file_details"]:
        print("The directory contains no files.")
    else:
        for file in report["file_details"]:
            print(f"{file['name'] + file['extension']:<25}{format_size(file['size']):<10}")

report = inspect_directory(Path(__file__).parent)
if not report:
    print("Directory path is invalid.")
else:
     display_report(report)