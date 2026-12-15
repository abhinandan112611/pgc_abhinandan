# Experiment 8 — Mixed-Precision GPU Training with PyTorch

## Objective
Compare full-precision (FP32) training with Automatic Mixed Precision (AMP), then evaluate AMP batch sizes 64, 128, and 256 using the CIFAR-10 image-classification dataset.

## Implementation
- Framework: PyTorch and Torchvision
- Dataset: CIFAR-10 (downloaded automatically on first run)
- Model: Convolutional neural network with convolution, batch normalization, ReLU, max-pooling, adaptive average pooling, and a 10-class classifier
- Training: 5 epochs per run, Adam optimizer
- AMP: CUDA autocast with FP16 and GradScaler
- Metrics: average epoch time (excluding the first warm-up epoch), total training time, final test accuracy, and peak allocated GPU memory

## Files
| File | Purpose |
|---|---|
| `step0_check.py` | Check PyTorch, CUDA, and GPU details |
| `lab_common.py` | Dataset loading, CNN, evaluation, training, and CSV output |
| `fp32_baseline.py` / `step2_fp32.py` | FP32 baseline run |
| `step3_amp.py` | AMP run at batch size 128 |
| `step4_batch_compare.py` | AMP comparison at batch sizes 64, 128, and 256 |
| `step5_plot_results.py` | Generate comparison charts |
| `results.csv` | Recorded experiment measurements |
| `*_comparison.svg` | Charts generated from the recorded measurements |

## Setup
Use a CUDA-enabled NVIDIA GPU and a compatible CUDA-enabled PyTorch installation.

```bash
python -m pip install -r requirements.txt
python step0_check.py
```

Run commands from this directory:

```bash
python step2_fp32.py
python step3_amp.py
python step4_batch_compare.py
python step5_plot_results.py
```

Each training script appends its result to `results.csv`. Running the scripts again adds additional rows. Back up or clear the CSV first if a clean repeatable run is required.

## Notes
- The training code keeps the complete CIFAR-10 tensors on the GPU. Ensure the GPU has sufficient available memory before starting.
- The CIFAR-10 archive and extracted dataset are intentionally excluded from Git; Torchvision downloads the dataset when needed.
- The CSV contains the measurements supplied with this experiment. They are preserved as recorded and are not represented as a fresh rerun during this upload.
- The supplied legacy `fp32_baseline.py` referenced functions that were absent from `lab_common.py`; it has been updated to use the shared experiment API.
