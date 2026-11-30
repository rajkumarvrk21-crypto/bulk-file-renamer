import argparse
from pathlib import Path

def rename_files(folder, prefix, apply=False):
    folder = Path(folder).expanduser()
    if not folder.is_dir():
        raise NotADirectoryError(folder)
    files = sorted((p for p in folder.iterdir() if p.is_file()), key=lambda p: p.name.lower())
    plans = []
    for index, source in enumerate(files, start=1):
        destination = source.with_name(f"{prefix}_{index:03d}{source.suffix.lower()}")
        if destination != source and destination.exists():
            raise FileExistsError(f"Destination already exists: {destination}")
        plans.append((source, destination))
    for source, destination in plans:
        print(f"{'Rename' if apply else 'Preview'}: {source.name} -> {destination.name}")
    if apply:
        # Temporary names prevent collisions when one target is another source name.
        temporary = []
        for index, (source, destination) in enumerate(plans):
            temp = source.with_name(f".rename_tmp_{index}{source.suffix}")
            source.rename(temp)
            temporary.append((temp, destination))
        for temp, destination in temporary:
            temp.rename(destination)
    else:
        print("Preview only. Add --apply to rename files.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Bulk rename files safely.")
    parser.add_argument("folder")
    parser.add_argument("--prefix", default="file")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    rename_files(args.folder, args.prefix, args.apply)
