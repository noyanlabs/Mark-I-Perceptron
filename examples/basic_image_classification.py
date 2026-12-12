import json
import numpy as np
from PIL import Image
from pathlib import Path
import sys

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from src.perceptron import run, fire_output_layer

# Prepare labled training data

training_image_folder = Path(__file__).parent / "training_data"

labeled_data = {}

with open(Path(__file__).parent / "training_data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

i = 0
for d in data.keys():
    img = Image.open(training_image_folder / d).convert("L")
    img = img.resize((20, 20))
    img_array = np.array(img)
    binary_array = (img_array < 128).astype(int)
    flattened_array = binary_array.flatten()
    labeled_data[i] = [flattened_array.tolist(), data[d]]
    i += 1

# Prepare labled testing data

labeled_testing_data = {}
testing_image_folder = Path(__file__).parent / "testing_data"

with open(Path(__file__).parent / "testing_data.json", "r", encoding="utf-8") as file:
    test_data = json.load(file)

j = 0
for t in test_data.keys():
    img = Image.open(testing_image_folder / t).convert("L")
    img = img.resize((20, 20))
    img_array = np.array(img)
    binary_array = (img_array < 128).astype(int)
    flattened_array = binary_array.flatten()
    labeled_testing_data[j] = [flattened_array.tolist(), test_data[t]]
    j += 1


inputs = []
for e in labeled_data.keys():
    inputs.append(labeled_data[e][0] + [0]*112)

outputs = []
for e in labeled_data.keys():
    outputs.append(labeled_data[e][1])

p = run(inputs, outputs, 100, 0.25, log = False)

for n in range(len(labeled_testing_data)):
    output = fire_output_layer((labeled_testing_data[n][0] + [0]*112), parameters=p)
    print(f"✅ {output}" if output == labeled_testing_data[n][1] else f"❌ {output}")