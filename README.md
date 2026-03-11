# Bioprinter Level Detection (Research Repository)

> **Status:** This repository is currently under active preparation while the associated paper is in peer review. Code documentation
and additional elements required for reproducibility such as datasets are still being finalized.

## Overview

This repository contains the experimental workspace used to develop and evaluate computer-vision methods for **platform detection** and **liquid level detection** in a bioprinter setup.

At this stage, the project is primarily notebook-driven and includes:
- Dataset preparation and ROI mapping
- Manual/assisted labeling workflows
- Training notebooks for classical and neural segmentation approaches
- Evaluation notebooks for platform and liquid level detection performance

## Repository Contents

- `leveldetection.py` — Core detection utilities used across experiments.
- `platform_detection_eval.ipynb` — Main platform detection evaluation workflow.
- `liquid_detection_eval.ipynb` — Main liquid level evaluation workflow.
- `train_bayes_model.ipynb` — Training for Bayesian/segmentation-style baseline models.
- `train_segmentation_model.ipynb` — Training pipeline for Tiny U-Net neural segmentation models.
- `train_test_split_stratified.py` — Stratified split generation script.
- Labeling and preprocessing notebooks (e.g., ROI clipping, liquid labeling, sweep processing).
- Supporting artifacts such as model YAML files and dataset mapping metadata.
- checkpoints — Trained weights for the Tiny U-Net model.
- logs — Training logs for the Tiny U-Net model. Can be visulized with `tensorboard --logdir='[path]'`
- Modelos por video [sweep] — Per-video models used for platform detection with classical (Bayesian) segmentation model.
  This approach requires training on one manually labelled image for each combination of platform/liquid color, this is
  performed in train_bayes_model.ipynb.


## Reproducibility Notes

- Some notebooks currently depend on local paths and external/private datasets. The
  datasets used for training will be uploaded shortly.
- Environment pinning and end-to-end execution scripts are being consolidated.
- Additional cleaned code modules and reproducibility instructions will be added soon.

## Citation

Citation information for the final article is not available yet because the paper is currently
under peer review.  However, a (preprint)[https://ssrn.com/abstract=5117771]
is available on SSRN, though it does not contain the results of the more detailed evaluation performed
here. The preprint can be cited as:

> Santos, Alejandro González and Usseglio, Nadina and Fernandez, Alba and García, Adrian and Flores, Julián and Garcia, Daniel Nieto,
> Enhancing Precision in Multi-Material Dlp Bioprinting: Addressing Material-Dependent Layer Thickness with Computer Vision and
> Convolutional Neural Networks. Available at SSRN: https://ssrn.com/abstract=5117771 or http://dx.doi.org/10.2139/ssrn.5117771

This section will be updated once the final article is published.

## Contact

For questions about the repository status or experiment setup, please open an issue in this repository.
