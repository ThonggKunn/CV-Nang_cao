import pandas as pd

models = [
"results/yolov8n/results.csv",
"results/yolov8s/results.csv",
"results/yolov8m/results.csv"
]

for m in models:

    data = pd.read_csv(m)

    best_map = data["metrics/mAP50(B)"].max()

    print(m, best_map)