# MANIFEST — Google GNM — Generative aNthropometric Model (head)

Licence: Apache-2.0 (code + weights)

| File | Bytes | SHA-256 | Source URL |
|---|---:|---|---|
| gnm_head.npz | 53328601 | 61d78bbfb4ad8e0b38495804a4caef3214d3df00f8c3f68761e63b41ce3747eb | https://huggingface.co/google/gnm-v3/resolve/main/v3_0/gnm_head.npz |
| checksums.sha256 | 165 | 9b6e17c19297a417bebf7803a40c462d042b3ac2b57a60a92a43e158704d46a8 | https://huggingface.co/google/gnm-v3/resolve/main/v3_0/checksums.sha256 |
| README.md | 5194 | 6c54d5ee3f182e500995dfbebbb677748ba25000dc626aa87d44923e5d730d9b | https://raw.githubusercontent.com/google/GNM/main/README.md |
| LICENSE | 12823 | ba12fffb7f905c67daa3e0d9656e8638d3a0d0eee70862ec17da7db429be19f0 | https://raw.githubusercontent.com/google/GNM/main/LICENSE |
| shape_README.md | 16738 | 2fa5a13b14ee75b053caf7af2b96ae163b57aea1ff0d48971c06838c9e0914e3 | https://raw.githubusercontent.com/google/GNM/main/gnm/shape/README.md |

NOTE sha256 of downloaded gnm_head.npz (61d78bbf...) does NOT match upstream checksums.sha256 entry d2388d93... although byte size matches HF X-Linked-Size 53328601 and npz loads cleanly (v3.0/head). Treat as unverified against upstream checksum; re-pull/confirm before production use. Full GNM code repo (~39.5MB uncompressed tree, mostly demo gifs) NOT pulled; only READMEs+LICENSE. Weights need the google/GNM python package (numpy/jax/torch/tf) or direct npz parsing.
