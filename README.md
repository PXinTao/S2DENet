# S2DENet: Shallow Suppression and Deep Enhancement Network for General Ultrasound Image Segmentation

PyTorch implementation of **S2DENet**, a lightweight, depth-differentiated ultrasound
image segmentation network. Shallow encoder stages suppress speckle noise while deep
stages enhance semantic/boundary features, using two purpose-built mechanisms:

- **MDiffConv** (Multi-order Differential Convolution) — processes high-frequency
  information with a chain of pixel-difference convolutions, suppressing speckle in
  shallow layers and enhancing boundaries in deep layers.
- **DiffSA** (Differential Self-Attention) — processes low-frequency information by
  differencing paired query/key projections before attention, suppressing common-mode
  noise; deep layers switch to standard self-attention for full semantic modeling.

With only 0.05M/0.15M parameters, S2DENet/S2DENet-Tiny achieve state-of-the-art or
competitive accuracy across ten public ultrasound segmentation datasets while running
at 80+ FPS.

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
  diff_conv.py           # pixel-difference conv ops + MDiffConv
  diffsa.py               # Differential Self-Attention
  transformer_blocks.py    # shared LayerNorm/FFN + standard self-attention block
  filters.py               # fixed low-pass / high-pass filters
  upsample.py              # DySample dynamic upsampling
  encoder.py               # 4-stage S2DEEncoder (shallow suppression / deep enhancement)
  decoder.py               # dual-path decoder (BoundaryDecoder + MaskDecoder)
  model.py                 # S2DENet / S2DENet_Tiny
test_model.py
```

## Citation

If you use this code, please cite:

```bibtex
@article{pang2026s2denet,
  title   = {S2DENet: Shallow Suppression and Deep Enhancement Network for General Ultrasound Image Segmentation},
  author  = {Pang, Xintao and Yang, Jinlin and Gao, Zhifan and Lin, Chuan and Sun, Yue and Li, Shuo and de With, Peter H. N. and Tan, Tao},
  journal = {Preprint submitted to Elsevier},
  year    = {2026}
}
```

## License

MIT
