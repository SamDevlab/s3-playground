# S3 Playground (1.5.0)

- **Live BitNet b1.58 Mini-LLM (instant load, zero Pyodide, pure .wasm):** https://samdevlab.github.io/s3-playground/bitnet.html
- **Live S3 Compiler Playground (compiles S3 → .wasm + WASM SIMD 128 client-side):** https://samdevlab.github.io/s3-playground/
- **Docs & Reproducible Benchmarks:** https://samdevlab.github.io/s3-playground/docs.html
- **Source & CLI (pip install s3-bootstrap):** https://github.com/SamDevlab/s3-language

Try **S3** — an experimental systems language built on **balanced ternary** (	rit in {-1, 0, +1}, 	ryte in [-364, +364], checked i64, IEEE-754 64) — directly in your browser with zero server and zero installation.

## Version

- Distribution: s3-bootstrap 1.5.0 (slim browser wheel, Apache-2.0)
- Standalone BitNet b1.58 Transformer LM: dist/bitnet_transformer_lm.wasm (34.2 KB, W3C WASM SIMD 128, 0 imports) + dist/bitnet_s3_lm.bin (80 KB 2-bit ternary weights, 199 KB total)
- License: Apache-2.0