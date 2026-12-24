# patchTST-natural-gas

Forecasting natural gas futures closing prices with PatchTST, compared against
Autoformer, DLinear, Informer and classical baselines (ARIMA, SARIMA, TBATS).

## Publication

This repository contains the code for:

> Muhamad Syukron. **A Patch-Based Transformer Approach to Nonlinear Dynamics
> Natural Gas Price Forecasting.** *International Journal of Computing Science
> and Applied Mathematics (IJCSAM)*, 11(2), 76–82, 2025.
> [doi:10.12962/j24775401.ijcsam.v11i2.8849](https://doi.org/10.12962/j24775401.ijcsam.v11i2.8849)
> · [Article page](https://journal.its.ac.id/index.php/ijcsam/article/view/8849)

## Results: paper and notebook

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

<details>
<summary>BibTeX</summary>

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

</details>

## Project structure

```
patchTST-natural-gas/
├── data/
│   ├── Data Historis Gas Alam Berjangka.csv   Historical natural gas futures prices
│   └── Data_Project_Gas_Alam.csv              Dataset used in the earlier final-project notebook
├── notebooks/
│   ├── all_models.ipynb        Full pipeline: data preparation and every model
│   ├── patchtst.ipynb          PatchTST
│   ├── autoformer.ipynb        Autoformer
│   ├── dlinear.ipynb           DLinear
│   ├── informer.ipynb          Informer
│   ├── visualization.ipynb     Training-loss comparison across models
│   └── archive/                Earlier versions, kept for reference
└── logs/                       Per-epoch train/validation loss for each model
```

## Running the notebooks

The notebooks were written for Google Colab. They mount Google Drive and read
data from `/content/drive/MyDrive/Patchtst/`. To run them, upload the files in
`data/` (and `logs/` for `visualization.ipynb`) to that Drive folder, or change
the paths at the top of each notebook.
