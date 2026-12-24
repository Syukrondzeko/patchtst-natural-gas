# A Patch-Based Transformer Approach to Nonlinear Dynamics Natural Gas Price Forecasting

**Paper:** [International Journal of Computing Science and Applied Mathematics (IJCSAM), 11(2), 76–82, 2025](https://doi.org/10.12962/j24775401.ijcsam.v11i2.8849) · [Article page](https://journal.its.ac.id/index.php/ijcsam/article/view/8849)  
**Status:** Published  
**Authors:** Muhamad Syukron

## 📖 About this paper

Natural gas prices move in ways that simple models do not follow well. The paper forecasts the closing price of natural gas futures with
PatchTST, a Transformer model that reads the series in short blocks (patches). It compares PatchTST with Autoformer, Informer, DLinear and
five statistical models. In the paper, PatchTST has the lowest errors.

![Training and validation loss of the four deep learning models](results/figures/training_loss.png)

## 📊 Main results

### Results: paper and notebook

The table compares Table III of the paper with the outputs saved in
`notebooks/all_models.ipynb`. MAPE is in %.

| Model | Paper MSE | Paper MAPE | Saved MSE | Saved MAPE | Same? |
|---|---|---|---|---|---|
| ARIMA | 1.5547 | 31.68 | 1.5547 | 31.68 | Yes |
| SARIMA | 0.4555 | 15.57 | 0.45 | 15.57 | Yes |
| Holt-Winters | 0.1245 | 8.98 | 0.12 | 7.58 | MAPE differs |
| TBATS | 0.3689 | 15.44 | 0.13 | 7.77 | No |
| Prophet | 0.3128 | 11.77 | 0.31 | 11.77 | Yes |
| Autoformer | 0.6073 | 16.88 | 0.6073 | 16.88 | Yes |
| Informer | 0.3848 | 15.28 | 0.3848 | 15.28 | Yes |
| DLinear | 0.1693 | 8.67 | 0.1693 | 8.67 | Yes |
| PatchTST | 0.1176 | 7.57 | 0.2232 | 10.21 | No |

- **PatchTST:** the run that produced the published 0.1176 is not saved in this
  repository. The saved values above use the settings given in the paper (60 days
  in, 20 days out, patch length 20, stride 20). A second saved run with other
  settings (64 days in, 10 days out, patch length 32, stride 3) gives an MSE of
  0.1346 and a MAPE of 8.45%.
- **Ranking:** in the paper, PatchTST has the lowest errors. In the saved outputs,
  Holt-Winters, TBATS and DLinear have lower errors than PatchTST with the paper's
  settings.
- **Holt-Winters:** the paper fixes the smoothing values at 0.2, 0.1 and 0.3. The
  notebook estimates them from the data.
- **TBATS:** the saved values use seasonal periods of 60 and 120 days. Another saved
  run with 5 and 120 days gives 1.62 and 32.37%.
- **SARIMA:** the paper gives an AIC of -44.82. The notebook prints 79.08.
- **Autoformer:** the notebook uses 92 days in and 24 days out, not 60 and 20.

## 🚀 Example usage

This command reads the scores saved in the main notebook and prints them next to the paper's Table III. It needs no training, no GPU and
no extra packages:

```bash
python scripts/compare_results.py
```

Output:

```text
model          paper MSE  saved MSE  paper MAPE  saved MAPE
ARIMA             1.5547     1.5547       31.68       31.68
SARIMA            0.4555     0.4500       15.57       15.57
Holt-Winters      0.1245     0.1200        8.98        7.58
TBATS             0.3689     0.1300       15.44        7.77
Prophet           0.3128     0.3100       11.77       11.77
Autoformer        0.6073     0.6073       16.88       16.88
Informer          0.3848     0.3848       15.28       15.28
DLinear           0.1693     0.1693        8.67        8.67
PatchTST          0.1176     0.2232        7.57       10.21
```

**How to read it**

1. *paper* columns are the values printed in the article, and *saved* columns are the values stored in the notebook.
2. Both errors are better when they are lower. MAPE is in %.
3. The notebook prints some scores with only two decimals, such as 0.45 for SARIMA. Small differences there come from rounding.

## 📁 Repository structure

```
├── README.md
├── LICENSE
├── requirements.txt
├── data/
│   ├── raw/
│   │   ├── Data Historis Gas Alam Berjangka.csv   natural gas futures prices, used in the paper
│   │   ├── Data_Project_Gas_Alam.csv              data of an earlier class project
│   │   └── runs/logs/                             loss per epoch of each deep learning model
│   └── processed/    (empty)
├── src/              (empty)
├── scripts/
│   └── compare_results.py    paper scores next to saved scores
├── notebooks/
│   ├── all_models.ipynb      data preparation and every model
│   ├── patchtst.ipynb, autoformer.ipynb, dlinear.ipynb, informer.ipynb
│   ├── visualization.ipynb   training loss of the four deep learning models
│   └── archive/              earlier versions
└── results/
    └── figures/
```

## 🗂️ Data

| Dataset | Source | Licence | Included here? |
|---|---|---|---|
| Natural gas futures prices, 24 June 2020 to 24 June 2025 | [Investing.com](https://www.investing.com/) | Terms of Investing.com (not checked) | Yes |

## ⚙️ Installation

```bash
pip install -r requirements.txt
```

The paper's experiments ran on Google Colab with an NVIDIA T4 GPU. The PatchTST, Informer and Autoformer code also needs the public
repositories that the notebooks download or unzip.

## 🔁 How to reproduce

The notebooks were written for Google Colab and read their files from `/content/drive/MyDrive/Patchtst/`.

| Step | What to do | Output |
|---|---|---|
| 1. Copy the data | Upload the two CSV files in `data/raw/` and the logs in `data/raw/runs/logs/` to that Drive folder, or change the paths in the notebooks | – |
| 2. Run all models | `notebooks/all_models.ipynb` | Scores of every model |
| 3. Draw the training loss | `notebooks/visualization.ipynb` | Training loss figure |
| 4. Compare with the paper | `python scripts/compare_results.py` | Table above |

New training runs can give different scores.

## 📝 Citation

```bibtex
@article{syukron2025patchtst,
  author  = {Syukron, Muhamad},
  title   = {A Patch-Based Transformer Approach to Nonlinear Dynamics Natural Gas Price Forecasting},
  journal = {International Journal of Computing Science and Applied Mathematics},
  volume  = {11},
  number  = {2},
  pages   = {76--82},
  year    = {2025},
  doi     = {10.12962/j24775401.ijcsam.v11i2.8849}
}
```

## 📄 Licence

- **Code:** [MIT](LICENSE).
- **Data:** the price data remain subject to the terms of Investing.com.
