import os
import random
import shutil
import re
from collections import defaultdict

# ===================== CONFIG =====================
BASE_DIR = r"D:\DoAnHocSau\dataset"

IMG_TRAIN = os.path.join(BASE_DIR, "images", "train")
LBL_TRAIN = os.path.join(BASE_DIR, "labels", "train")

IMG_TEST = os.path.join(BASE_DIR, "images", "test")
LBL_TEST = os.path.join(BASE_DIR, "labels", "test")

PILL_TEST_RATIO = 0.15     # % pill IDs cho test
OTHER_TEST_RATIO = 0.10    # % ảnh non-pill cho test
SEED = 42
# ==================================================

random.seed(SEED)
os.makedirs(IMG_TEST, exist_ok=True)
os.makedirs(LBL_TEST, exist_ok=True)

# Regex bắt pill ID chuẩn VAIPE
pill_regex = re.compile(r"(VAIPE_P_\d+)")

pill_groups = defaultdict(list)
other_images = []

# 1️⃣ Quét toàn bộ train
for img in os.listdir(IMG_TRAIN):
    if not img.lower().endswith((".jpg", ".png", ".jpeg")):
        continue

    match = pill_regex.search(img)
    if match:
        pill_id = match.group(1)
        pill_groups[pill_id].append(img)
    else:
        other_images.append(img)

print(f"Detected pill IDs        : {len(pill_groups)}")
print(f"Other / negative images  : {len(other_images)}")

# 2️⃣ Chia test theo pill ID (QUAN TRỌNG)
pill_ids = list(pill_groups.keys())
random.shuffle(pill_ids)

num_test_pills = int(len(pill_ids) * PILL_TEST_RATIO)
test_pill_ids = set(pill_ids[:num_test_pills])

print(f"Pill IDs used for test   : {len(test_pill_ids)}")

moved_pill_imgs = 0
for pid in test_pill_ids:
    for img in pill_groups[pid]:
        shutil.move(
            os.path.join(IMG_TRAIN, img),
            os.path.join(IMG_TEST, img)
        )

        lbl = os.path.splitext(img)[0] + ".txt"
        src_lbl = os.path.join(LBL_TRAIN, lbl)
        if os.path.exists(src_lbl):
            shutil.move(
                src_lbl,
                os.path.join(LBL_TEST, lbl)
            )
        moved_pill_imgs += 1

print(f"Moved pill images        : {moved_pill_imgs}")

# 3️⃣ Chia random ảnh negative / other
random.shuffle(other_images)
num_other_test = int(len(other_images) * OTHER_TEST_RATIO)

for img in other_images[:num_other_test]:
    shutil.move(
        os.path.join(IMG_TRAIN, img),
        os.path.join(IMG_TEST, img)
    )

    lbl = os.path.splitext(img)[0] + ".txt"
    src_lbl = os.path.join(LBL_TRAIN, lbl)
    if os.path.exists(src_lbl):
        shutil.move(
            src_lbl,
            os.path.join(LBL_TEST, lbl)
        )

print(f"Moved other images       : {num_other_test}")
print("✅ TEST SET CREATED CORRECTLY (NO LEAKAGE)")
