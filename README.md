# Parameter-Efficient Fine-Tuning with LoRA

### EEE 511 — Artificial Neural Computation | Arizona State University

**Team 4:** Bolivar Beleno, Sarvesh Kadam, Jacob Poland

## 1. Project Overview

This project investigates whether Low-Rank Adaptation (LoRA) can adapt a pretrained Transformer for sentiment classification while updating substantially fewer parameters than conventional full fine-tuning.

We reproduce a comparison using **RoBERTa-base** and the **Stanford Sentiment Treebank (SST-2)** dataset from the GLUE benchmark.

Our primary research question is:

> Can LoRA achieve validation accuracy comparable to full fine-tuning while significantly reducing trainable parameters, training time, and GPU memory usage?

The project is based on:

Hu et al., *LoRA: Low-Rank Adaptation of Large Language Models*, ICLR 2022.

[Original paper](https://openreview.net/forum?id=nZeVKeeFYf9)

## 2. Experimental Setup

| Component | Configuration |
|---|---|
| Base model | RoBERTa-base |
| Dataset | GLUE SST-2 |
| Training samples | 67,349 |
| Validation samples | 872 |
| Hardware | NVIDIA GeForce RTX 3070 (8 GB) |
| Framework | PyTorch, Hugging Face Transformers, PEFT |
| Optimizer | AdamW |
| Batch size | 8 |
| Maximum sequence length | 128 |
| Precision | FP16 mixed precision |
| Random seed | 42 |
| Completed training | 1 epoch per method |

### Full Fine-Tuning

All 124,647,170 model parameters are trainable.

- Learning rate: 2e-5
- Weight decay: 0.01

### LoRA

The pretrained RoBERTa backbone is frozen, with low-rank adapters added to the query and value projections.

- Rank: 8
- LoRA alpha: 16
- LoRA dropout: 0.05
- Learning rate: 2e-4
- Weight decay: 0.01
- Trainable adapter parameters: 294,912
- Trainable classification-head parameters: 592,130
- Total trainable parameters: 887,042

## 3. Preliminary Experimental Results

Results after one training epoch:

| Metric | Full Fine-Tuning | LoRA |
|---|---:|---:|
| Trainable parameters | 124,647,170 | 887,042 |
| Training accuracy | 90.23% | 89.95% |
| Validation accuracy | 92.20% | 92.55% |
| Training loss | 0.3361 | 0.2882 |
| Validation loss | 0.2808 | 0.2367 |
| Training time | 595.20 s | 359.82 s |
| Peak allocated GPU memory | 3.28 GB | 0.83 GB |

**Key findings:**

- **140.52× fewer trainable parameters** with LoRA.
- **39.55% shorter training time** under the tested configurations.
- **74.64% reduction in peak PyTorch allocated GPU memory.**
- Comparable validation accuracy, with LoRA approximately 0.34 percentage points higher in this experiment.

These are preliminary, single-seed, one-epoch results. The methods used different learning rates. The observed differences should not be interpreted as universal performance advantages.

Training time excludes separate validation and checkpoint saving. GPU memory refers to PyTorch's peak allocated CUDA memory.

## 4. Training Loss Comparison

![Training Loss Comparison](results/training_loss_comparison.png)

Training losses are shown using a 200-batch moving average.

## 5. LoRA Classification Performance

![LoRA Confusion Matrix](results/lora_confusion_matrix.png)

On the 872-example validation set, LoRA correctly classified 807 examples, achieving 92.55% accuracy.

Negative and positive recall both exceeded 91%.

## 6. Repository Structure

```text
eee511-lora-sst2/
├── 01_exploration.ipynb
├── 02_training.ipynb
├── results/
│   ├── comparison.json
│   ├── full_ft_config.json
│   ├── full_ft_history.json
│   ├── lora_config.json
│   ├── lora_history.json
│   ├── training_loss_comparison.png
│   └── lora_confusion_matrix.png
├── Team4_Beleno_LoRA_Checkpoint2_Progress_Update.pptx
├── .gitignore
└── README.md
```

Large model checkpoints are excluded from Git version control.

## 7. Running the Project

The experiments were developed using Python 3.12 and a CUDA-enabled PyTorch installation.

Primary libraries:

- PyTorch
- Transformers
- PEFT
- Datasets
- Accelerate
- NumPy
- Matplotlib
- Scikit-learn

The notebooks are organized as follows:

**`01_exploration.ipynb`**

Introduces SST-2, tokenization, RoBERTa forward propagation, loss computation, backpropagation, and parameter updates.

**`02_training.ipynb`**

Contains the dataset preparation, training procedures, evaluation functions, checkpoint saving, full fine-tuning experiment, LoRA experiment, and comparison analysis.

To reproduce the work, create a compatible Python environment, install the required libraries, open Jupyter Notebook, and follow the cells in order. Review the configuration before running the full training experiments.

The project was tested