"""What the browser playground runs inside Pyodide: compile and run one S3 program.

The same functions run in ordinary CPython, so the playground's behaviour is covered by
tests/test_playground.py. It uses only the pure-Python compiler, emulator, and optional
WebAssembly Core emitter; nothing here needs a native toolchain.
"""

from __future__ import annotations

import base64

from bootstrap.s3.pipeline import compile_source, run_source

MAX_INSTRUCTIONS = 200_000


def _safe_assembly_text(compilation) -> str:
    try:
        return compilation.assembly_text
    except Exception as error:  # the text renderer does not cover every opcode yet (for example f64)
        return f"(o assembly em texto ainda não cobre este programa: {error})"


def run(source: str, optimization: str = "O0") -> dict[str, object]:
    """Return {"ok", "result", "error", "assembly"} for one program."""
    try:
        compilation = compile_source(source, optimization=optimization)
    except Exception as error:  # compile errors are shown to the user, not raised
        return {"ok": False, "result": None, "error": str(error), "assembly": ""}
    assembly = _safe_assembly_text(compilation)
    try:
        result = run_source(source, optimization=optimization, max_instructions=MAX_INSTRUCTIONS)
    except Exception as error:  # runtime traps, such as a tryte overflow
        return {"ok": False, "result": None, "error": str(error), "assembly": assembly}
    return {"ok": True, "result": result, "error": "", "assembly": assembly}


def compile_wasm(
    source: str,
    optimization: str = "O0",
    fuel: int = MAX_INSTRUCTIONS,
    enable_simd: bool = False,
) -> dict[str, object]:
    """Compile S3 source to an executable WebAssembly Core (.wasm) binary for browser execution."""
    try:
        compilation = compile_source(source, optimization=optimization)
    except Exception as error:
        return {
            "ok": False,
            "wasm_b64": "",
            "wasm_bytes": 0,
            "wasm_sha256": "",
            "functions": [],
            "assembly": "",
            "error": str(error),
        }
    assembly = _safe_assembly_text(compilation)
    try:
        from bootstrap.s3.backends.wasm_core import compile_source_to_wasm

        artifact = compile_source_to_wasm(
            source,
            optimization=optimization,
            instruction_limit=int(fuel),
            allow_i64_arrays=True,
            allow_packed_slices=True,
            enable_simd=bool(enable_simd),
        )
    except Exception as error:
        return {
            "ok": False,
            "wasm_b64": "",
            "wasm_bytes": 0,
            "wasm_sha256": "",
            "functions": [],
            "assembly": assembly,
            "error": str(error),
        }
    return {
        "ok": True,
        "wasm_b64": base64.b64encode(artifact.module_bytes).decode("ascii"),
        "wasm_bytes": len(artifact.module_bytes),
        "wasm_sha256": artifact.module_sha256,
        "functions": [
            {
                "name": fn.name,
                "blocks": fn.block_count,
                "lowering": fn.lowering,
            }
            for fn in artifact.analyses
        ],
        "assembly": assembly,
        "error": "",
    }


def compare_o0_o1(source: str) -> dict[str, object]:
    """Return O0 vs O1 assembly line and byte counts for the Playground optimizer meter."""
    try:
        o0_asm = _safe_assembly_text(compile_source(source, optimization="O0"))
        o1_asm = _safe_assembly_text(compile_source(source, optimization="O1"))
    except Exception as error:
        return {"ok": False, "error": str(error)}
    o0_lines = len(o0_asm.splitlines())
    o1_lines = len(o1_asm.splitlines())
    return {
        "ok": True,
        "o0_lines": o0_lines,
        "o1_lines": o1_lines,
        "o0_bytes": len(o0_asm.encode("utf-8")),
        "o1_bytes": len(o1_asm.encode("utf-8")),
        "reduction_pct": round((1.0 - (o1_lines / o0_lines)) * 100.0, 1) if o0_lines else 0.0,
    }
