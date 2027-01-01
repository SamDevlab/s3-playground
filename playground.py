"""What the browser playground runs inside Pyodide: compile and run one S3 program.

The same function runs in ordinary CPython, so the playground's behaviour is covered by
tests/test_playground.py. It uses only the pure-Python compiler and the emulator; nothing
here needs a native toolchain.
"""

from __future__ import annotations

from bootstrap.s3.pipeline import compile_source, run_source

MAX_INSTRUCTIONS = 200_000


def run(source: str, optimization: str = "O0") -> dict[str, object]:
    """Return {"ok", "result", "error", "assembly"} for one program."""
    try:
        compilation = compile_source(source, optimization=optimization)
    except Exception as error:  # compile errors are shown to the user, not raised
        return {"ok": False, "result": None, "error": str(error), "assembly": ""}
    try:
        assembly = compilation.assembly_text
    except Exception as error:  # the text renderer does not cover every opcode yet (for example i64)
        assembly = f"(o assembly em texto ainda não cobre este programa: {error})"
    try:
        result = run_source(source, optimization=optimization, max_instructions=MAX_INSTRUCTIONS)
    except Exception as error:  # runtime traps, such as a tryte overflow
        return {"ok": False, "result": None, "error": str(error), "assembly": assembly}
    return {"ok": True, "result": result, "error": "", "assembly": assembly}
