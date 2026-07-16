# S²DENet: Shallow Suppression and Deep Enhancement Network for General Ultrasound Image Segmentation

**Accepted at Medical Image Analysis** (in press)

## Overview

![S²DENet Architecture](assets/Network.jpg)

Figure 1. Overall architecture of **S²DENet**, illustrating shallow suppression in early layers and deep enhancement in later layers.

S²DENet introduces a depth-differentiated hierarchical processing paradigm that employs shallow suppression in noise-dominated early layers and deep enhancement in semantically-rich later layers. This approach achieves state-of-the-art performance with minimal computational overhead.

### Key Features
- **Ultra-Lightweight**: Only 0.05M/0.15M parameters (99% reduction vs existing methods)
- **High Performance**: SOTA results on 9/10 public ultrasound datasets
- **Real-Time Inference**: 81-82 FPS on NVIDIA RTX A8000
- **Clinical Ready**: Suitable for resource-constrained environments

## Architecture
### Hierarchical Processing Strategy

![Hierarchical Depth-Differentiated Processing](assets/hierarchical_processing.jpg)

Figure 2. Depth-differentiated hierarchical processing: shallow layers focus on noise suppression, while deep layers emphasize semantic enhancement.

### Core Components
- **Multi-order Differential Convolution (MDiffConv)**: High-frequency feature processing with depth-specific strategies — suppresses speckle noise in shallow layers, enhances boundaries in deep layers.
- **Differential Self-Attention (DiffSA)**: Noise-robust attention mechanism that differences paired query/key projections before attention to suppress common-mode noise, preserving structural information; deep layers switch to standard self-attention for full semantic modeling.
- **Hierarchical Design**: Specialized processing for different network depths.

## Performance Comparison
### Weight L2 Normalization in MDiffConv

![Weight L2 Norm in MDiffConv](assets/WeightL2Norm.jpg)

Figure 3. L2 norm distribution of convolutional weights in MDiffConv, showing stronger responses for high-frequency structural patterns.

| Method | AvgDice (%) | Params (M) | MACs (G) | FPS |
|--------|-------------|------------|----------|-----|
| U-Net | 74.59 | 34.53 | 65.52 | 87 |
| TransUNet | 84.92 | 105.28 | 24.67 | 59 |
| MobileUViT | 87.65 | 6.21 | 10.43 | 69 |
| **S²DENet** | **88.68** | **0.15** | **0.77** | **81** |
| **S²DENet-Tiny** | **87.44** | **0.05** | **0.27** | **82** |

## Datasets

Evaluated on 10 public ultrasound datasets:
- Breast: BUSI, BUSIS, BUS_BRA, UDIAT
- Kidney: KidneyUS
- Fetal: Fetal-HC
- Carotid: CCAU
- Thyroid: DDTI
- Muscle: FALLMUD
- Cardiac: EchoNetED

## Installation

```bash
pip install -r requirements.txt
```

## Usage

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

## Project structure

```
s2denet/
  diff_conv.py             # pixel-difference conv ops + MDiffConv
  diffsa.py                # Differential Self-Attention
  transformer_blocks.py    # shared LayerNorm/FFN + standard self-attention block
  filters.py                # fixed low-pass / high-pass filters
  upsample.py               # DySample dynamic upsampling
  encoder.py                 # 4-stage S2DEEncoder (shallow suppression / deep enhancement)
  decoder.py                  # dual-path decoder (BoundaryDecoder + MaskDecoder)
  model.py                     # S2DENet / S2DENet_Tiny
assets/                        # figures used in this README
test_model.py
```

## Citation

If you use this code, please cite:

```bibtex
@article{pang2026s2denet,
  title   = {S²DENet: Shallow Suppression and Deep Enhancement Network for General Ultrasound Image Segmentation},
  author  = {Pang, Xintao and Yang, Jinlin and Gao, Zhifan and Lin, Chuan and Sun, Yue and Li, Shuo and de With, Peter H. N. and Tan, Tao},
  journal = {Medical Image Analysis},
  year    = {2026},
  note    = {in press}
}
```

## License

MIT
