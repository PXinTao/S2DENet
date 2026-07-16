<div align="center">

# S²DENet

### Shallow Suppression and Deep Enhancement Network for General Ultrasound Image Segmentation

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-1.13%2B-EE4C2C.svg?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Journal](https://img.shields.io/badge/Medical%20Image%20Analysis-in%20press-success.svg)](#citation)

**0.05M params · 0.77G MACs · 81+ FPS · SOTA on 9/10 public ultrasound datasets**

[Overview](#-overview) • [Architecture](#-architecture) • [Results](#-results) • [Installation](#-installation) • [Usage](#-usage) • [Citation](#-citation)

</div>

---

## 📖 Overview

<p align="center">
  <img src="assets/Network.jpg" alt="S²DENet Architecture" width="850">
</p>
<p align="center"><sub><b>Figure 1.</b> Overall architecture of S²DENet — shallow suppression in early layers, deep enhancement in later layers.</sub></p>

Ultrasound images are dominated by speckle noise in shallow, high-resolution feature maps, while deep features carry rich semantic structure. Most segmentation networks apply the same processing strategy at every depth, forcing a single mechanism to both denoise and enhance.

**S²DENet** rejects this one-size-fits-all approach. It introduces a **depth-differentiated hierarchical design**: shallow layers actively *suppress* noise, deep layers actively *enhance* semantic and boundary detail — reaching state-of-the-art accuracy with a fraction of the usual parameter budget.

<table>
<tr>
<td width="25%" align="center">🪶<br><b>Ultra-Lightweight</b><br><sub>0.05M / 0.15M params<br>(99%↓ vs. SOTA)</sub></td>
<td width="25%" align="center">🎯<br><b>High Performance</b><br><sub>SOTA on 9/10 public<br>ultrasound datasets</sub></td>
<td width="25%" align="center">⚡<br><b>Real-Time</b><br><sub>81–82 FPS on<br>RTX A8000</sub></td>
<td width="25%" align="center">🏥<br><b>Clinical Ready</b><br><sub>Built for resource-<br>constrained deployment</sub></td>
</tr>
</table>

## 🏗️ Architecture

### Hierarchical Processing Strategy

<p align="center">
  <img src="assets/hierarchical_processing.jpg" alt="Hierarchical Depth-Differentiated Processing" width="750">
</p>
<p align="center"><sub><b>Figure 2.</b> Depth-differentiated processing: shallow layers suppress noise, deep layers enhance semantics.</sub></p>

### Core Components

| Module | Role |
|---|---|
| 🌀 **MDiffConv** <br><sub>Multi-order Differential Convolution</sub> | Processes high-frequency information with depth-specific strategy: **suppresses** speckle noise in shallow layers, **enhances** boundaries in deep layers. |
| 🧠 **DiffSA** <br><sub>Differential Self-Attention</sub> | Differences paired query/key projections *before* computing attention to cancel common-mode noise; deep layers switch to standard self-attention for full semantic modeling. |
| 🪜 **Hierarchical Design** | Routes each network depth to the strategy it actually needs, instead of one uniform mechanism throughout. |

## 📊 Results

<p align="center">
  <img src="assets/WeightL2Norm.jpg" alt="Weight L2 Norm in MDiffConv" width="750">
</p>
<p align="center"><sub><b>Figure 3.</b> L2 norm distribution of MDiffConv weights — stronger responses on high-frequency structural patterns.</sub></p>

<div align="center">

| Method | AvgDice (%) | Params (M) | MACs (G) | FPS |
|:---|:---:|:---:|:---:|:---:|
| U-Net | 74.59 | 34.53 | 65.52 | 87 |
| TransUNet | 84.92 | 105.28 | 24.67 | 59 |
| MobileUViT | 87.65 | 6.21 | 10.43 | 69 |
| **S²DENet** | **88.68** 🥇 | **0.15** | **0.77** | **81** |
| **S²DENet-Tiny** | **87.44** 🥈 | **0.05** | **0.27** | **82** |

</div>

### Datasets

Evaluated across **10 public ultrasound datasets** spanning 7 anatomical regions:

`BUSI` `BUSIS` `BUS_BRA` `UDIAT` (breast) · `KidneyUS` (kidney) · `Fetal-HC` (fetal head) · `CCAU` (carotid) · `DDTI` (thyroid) · `FALLMUD` (muscle) · `EchoNetED` (cardiac)

## ⚙️ Installation

```bash
git clone https://github.com/PXinTao/S2DENet.git
cd S2DENet
pip install -r requirements.txt
```

## 🚀 Usage

```python
import torch
from s2denet import S2DENet, S2DENet_Tiny

model = S2DENet(in_channels=8, num_class=1, return_edge=True)
x = torch.randn(1, 3, 256, 256)
out, edge = model(x)          # out: segmentation mask, edge: boundary map

tiny = S2DENet_Tiny(num_class=1, return_edge=False)
mask = tiny(x)                # single output when return_edge=False
```

Run the smoke test:

```bash
python test_model.py
```

<details>
<summary>📁 <b>Project structure</b></summary>

```
S2DENet/
├── s2denet/
│   ├── diff_conv.py           # pixel-difference conv ops + MDiffConv
│   ├── diffsa.py              # Differential Self-Attention
│   ├── transformer_blocks.py  # shared LayerNorm/FFN + standard self-attention block
│   ├── filters.py             # fixed low-pass / high-pass filters
│   ├── upsample.py            # DySample dynamic upsampling
│   ├── encoder.py             # 4-stage S2DEEncoder (shallow suppression / deep enhancement)
│   ├── decoder.py             # dual-path decoder (BoundaryDecoder + MaskDecoder)
│   └── model.py                # S2DENet / S2DENet_Tiny
├── assets/                      # figures used in this README
├── test_model.py
└── requirements.txt
```

</details>

## 📝 Citation

If you find S²DENet useful in your research, please cite:

```bibtex
@article{pang2026s2denet,
  title   = {S²DENet: Shallow Suppression and Deep Enhancement Network for General Ultrasound Image Segmentation},
  author  = {Pang, Xintao and Yang, Jinlin and Gao, Zhifan and Lin, Chuan and Sun, Yue and Li, Shuo and de With, Peter H. N. and Tan, Tao},
  journal = {Medical Image Analysis},
  year    = {2026},
  note    = {in press}
}
```

## 📄 License

Released under the [MIT License](LICENSE).
