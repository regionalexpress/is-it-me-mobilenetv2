from pathlib import Path
import random
import shutil
import kagglehub

target_dir = Path(__file__).resolve().parents[1] / "data/raw/other_faces"
target_dir.mkdir(parents=True, exist_ok=True)

for file in target_dir.glob("lfw_other_*.jpg"):
    file.unlink()

lfw_path = Path(kagglehub.dataset_download("jessicali9530/lfw-dataset"))
all_images = list(lfw_path.rglob("*.jpg"))

images_by_person = {}

for img in all_images:
    images_by_person.setdefault(img.parent.name, []).append(img)

selected_people = random.sample(list(images_by_person.keys()), 400)

for i, person in enumerate(selected_people, start=1):
    src = random.choice(images_by_person[person])
    dst = target_dir / f"lfw_other_{i:04d}_{person}.jpg"
    shutil.copy2(src, dst)

print("400 images of other faces copied.")
