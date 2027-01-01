# S3 Playground

**Live Playground:** https://samdevlab.github.io/s3-playground/

Try **S3** — an experimental systems language built on **balanced ternary** (`trit`, `tryte` in `-364..364`, checked `i64`, IEEE-754 `f64`) — directly in your browser with zero installation.

The reference compiler and emulator (`s3-bootstrap 1.0.3`, Apache-2.0) run client-side inside [Pyodide](https://pyodide.org) (WebAssembly); no server is required.

---

Experimente a linguagem **S3** diretamente no navegador, sem instalar nada:

- **Abrir agora:** https://samdevlab.github.io/s3-playground/
- Escolha um dos 8 exemplos do tutorial (incluindo `05-arrays-recursao.s3` com `i64`, `06-condicionais-if.s3` com `if`/`elif`/`else`, `07-for-e-logica.s3` com `for i in 0..6:` e operadores lógicos `and`/`or`/`not`, e `overflow.s3` demonstrando overflow *checked* de `tryte`) ou escreva seu próprio programa S3 e clique em **Rodar** para ver o resultado e o `.s3asm 0.6.0` gerado.

## Version

- Distribution: `s3-bootstrap 1.0.3`
- Source commit: `d92db0f6` (`v1.0.3`)
- License: Apache-2.0
