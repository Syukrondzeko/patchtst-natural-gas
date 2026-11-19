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

PatchTST outperformed the statistical and other deep learning models in the
paper, reaching an MSE of 0.1176 and a MAPE of 7.57%.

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
