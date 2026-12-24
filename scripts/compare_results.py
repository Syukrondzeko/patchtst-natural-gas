"""Print the paper's Table III next to the scores saved in notebooks/all_models.ipynb (no training)."""
import json
import re
from pathlib import Path

NB = Path(__file__).resolve().parents[1] / "notebooks" / "all_models.ipynb"
PAPER = {  # Table III: MSE, MAPE (%)
    "ARIMA": (1.5547, 31.68), "SARIMA": (0.4555, 15.57), "Holt-Winters": (0.1245, 8.98), "TBATS": (0.3689, 15.44),
    "Prophet": (0.3128, 11.77), "Autoformer": (0.6073, 16.88), "Informer": (0.3848, 15.28), "DLinear": (0.1693, 8.67),
    "PatchTST": (0.1176, 7.57),
}
# notebook cell that printed each score; PatchTST is the run with the settings given in the paper
CELL = {"ARIMA": 45, "SARIMA": 58, "Holt-Winters": 67, "TBATS": 63, "Prophet": 65, "Autoformer": 27, "Informer": 34, "DLinear": 29, "PatchTST": 41}

cells = json.loads(NB.read_text(encoding="utf-8"))["cells"]
print(f"{'model':<14}{'paper MSE':>10}{'saved MSE':>11}{'paper MAPE':>12}{'saved MAPE':>12}")
for name, (mse, mape) in PAPER.items():
    text = "".join("".join(o.get("text", "")) for o in cells[CELL[name]]["outputs"])
    s_mse = float(re.findall(r"(?:Final Test |Test )?MSE: *([\d.]+)", text)[-1])
    raw = re.findall(r"MAPE(?: \(%\))?: *([\d.]+)(%?)", text)[-1]
    s_mape = float(raw[0]) * (1 if raw[1] or "MAPE (%)" in text else 100)
    print(f"{name:<14}{mse:>10.4f}{s_mse:>11.4f}{mape:>12.2f}{s_mape:>12.2f}")
