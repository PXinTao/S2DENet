"""Smoke test: builds S2DENet and S2DENet-Tiny and runs a forward pass."""
import torch

from s2denet import S2DENet, S2DENet_Tiny


def main():
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dummy_input = torch.randn(1, 3, 256, 256, device=device)

    model = S2DENet(in_channels=8, num_class=1, return_edge=True).to(device)
    out, edge = model(dummy_input)
    print(f"S2DENet       -> out: {tuple(out.shape)}, edge: {tuple(edge.shape)}")

    tiny = S2DENet_Tiny(num_class=1, return_edge=True).to(device)
    out_tiny, edge_tiny = tiny(dummy_input)
    print(f"S2DENet-Tiny  -> out: {tuple(out_tiny.shape)}, edge: {tuple(edge_tiny.shape)}")

    num_params = sum(p.numel() for p in model.parameters())
    num_params_tiny = sum(p.numel() for p in tiny.parameters())
    print(f"S2DENet params: {num_params / 1e6:.2f}M")
    print(f"S2DENet-Tiny params: {num_params_tiny / 1e6:.2f}M")


if __name__ == "__main__":
    main()
