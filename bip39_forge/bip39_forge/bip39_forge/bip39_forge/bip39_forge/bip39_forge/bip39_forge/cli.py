"""Command-line interface for BIP-39 Seed Forge v3.0."""

import argparse
import json
import sys
import time
from pathlib import Path

from . import __version__
from .pipeline import BIP39Pipeline, VALID_WORD_COUNTS


class C:
    RESET = "\033[0m"; BOLD = "\033[1m"; DIM = "\033[2m"
    CYAN = "\033[36m"; GREEN = "\033[32m"; YELLOW = "\033[33m"
    RED = "\033[31m"; MAGENTA = "\033[35m"; BLUE = "\033[34m"

    @staticmethod
    def on():
        return sys.stdout.isatty()


def _c(color, text):
    return f"{color}{text}{C.RESET}" if C.on() else text


# ============================================================
# NEW v3.0 BANNER
# ============================================================
BANNER = r"""
{cyan}██████╗ ██╗██████╗ ██████╗  ██████╗     ███████╗ ██████╗ ██████╗  ██████╗ ███████╗
{cyan}██╔══██╗██║██╔══██╗╚════██╗██╔════╝     ██╔════╝██╔═══██╗██╔══██╗██╔════╝ ██╔════╝
{cyan}██████╔╝██║██████╔╝ █████╔╝███████╗     █████╗  ██║   ██║██████╔╝██║  ███╗█████╗
{cyan}██╔══██╗██║██╔═══╝  ╚═══██╗██╔══██╗     ██╔══╝  ██║   ██║██╔══██╗██║   ██║██╔══╝
{cyan}██████╔╝██║██║     ██████╔╝╚██████╔╝    ██║     ╚██████╔╝██║  ██║╚██████╔╝███████╗
{cyan}╚═════╝ ╚═╝╚═╝     ╚═════╝  ╚═════╝     ╚═╝      ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚══════╝{reset}

{yellow}                          ━━━  BIP-39  SEED  FORGE  ━━━{reset}
{green}                     v{version}  •  Cryptographic Mnemonic Engine{reset}
{dim}                              Bitcoin BIP-39 Standard{reset}
"""


def print_banner():
    print(BANNER.format(
        cyan=C.CYAN, green=C.GREEN, yellow=C.YELLOW,
        dim=C.DIM, version=__version__, reset=C.RESET
    ))


# ============================================================
# THE STAR DISPLAY — shows 12 (or N) words BIG and clear
# ============================================================
def display_words(result, idx=None, total=None):
    """
    Prominently show the final words in a bordered box.
    Every word is numbered and color-highlighted.
    """
    wc = result.word_count
    title = "  YOUR SEED PHRASE  "
    if idx is not None and total is not None and total > 1:
        title = f"  PHRASE #{idx} OF {total}  "

    border_top = "╔" + "═" * 66 + "╗"
    border_bot = "╚" + "═" * 66 + "╝"
    border_mid = "╠" + "═" * 66 + "╣"

    print(_c(C.CYAN, border_top))
    print(_c(C.CYAN, "║") + _c(C.YELLOW + C.BOLD, title.center(66)) + _c(C.CYAN, "║"))
    print(_c(C.CYAN, border_mid))

    # Numbered word grid: 3 columns × 4 rows for 12 words, etc.
    num_cols = 3
    rows = (wc + num_cols - 1) // num_cols
    col_width = 20

    for row in range(rows):
        line = ""
        for col in range(num_cols):
            i = row + col * rows
            if i >= wc:
                line += " " * col_width
                continue
            word = result.words[i]
            num = f"{i+1:>2}."
            cell = f"{_c(C.DIM, num)} {_c(C.GREEN + C.BOLD, word)}"
            # pad to col_width visible chars
            visible = len(num) + 1 + len(word)
            pad = col_width - visible
            line += cell + (" " * max(pad, 1))
        print(_c(C.CYAN, "║") + " " + line.ljust(66) + _c(C.CYAN, "║"))

    print(_c(C.CYAN, border_mid))

    # Metadata line
    meta = (f"  Entropy: {result.entropy_bits} bits  |  "
            f"Checksum: {result.checksum_bits} bits  |  "
            f"Words: {wc}  |  ")
    valid_txt = _c(C.GREEN + C.BOLD, "✓ VERIFIED") if result.valid else _c(C.RED + C.BOLD, "✗ INVALID")
    print(_c(C.CYAN, "║") + " " + meta + valid_txt + " " * max(66 - len(meta) - 10, 1) + _c(C.CYAN, "║"))
    print(_c(C.CYAN, border_bot))


# ============================================================
# SUBCOMMAND: start  ← NEW!
# ============================================================
def cmd_start(args) -> int:
    """
    START — launch the full calculation pipeline.
    Prints banner, runs generation, displays the 12/15/18/21/24 words BIG.
    """
    if not args.no_banner:
        print_banner()

    pipeline = BIP39Pipeline()
    n = args.count
    word_count = args.words

    print(f"\n{_c(C.BOLD, '[▶] STARTING CALCULATION PIPELINE')}")
    print(f"     Word count:  {_c(C.YELLOW, str(word_count))}")
    print(f"     Entropy:     {_c(C.YELLOW, str(VALID_WORD_COUNTS[word_count][0]))} bits")
    print(f"     Phrases:     {_c(C.YELLOW, str(n))}")
    print(f"     Seed:        {_c(C.YELLOW, args.seed or 'OS CSPRNG')}\n")

    results = []
    for i in range(n):
        # --- step 1: entropy ---
        print(f"{_c(C.BOLD, f'[1/{n}] Computing entropy...')}", end=" ", flush=True)
        t0 = time.perf_counter()
        r = pipeline.generate(word_count, entropy_hex=args.seed if args.seed and n == 1 else None)
        elapsed_ms = (time.perf_counter() - t0) * 1000

        print(_c(C.GREEN, f"✓ {r.entropy_hex[:16]}... ({elapsed_ms:.2f} ms)"))
        print(f"  {_c(C.BOLD, '[2]')} SHA-256 checksum:  "
              f"{_c(C.GREEN, r.checksum_hex_bits)} "
              f"({r.checksum_bits} bits from {r.sha256_hex[:16]}...)")
        print(f"  {_c(C.BOLD, '[3]')} Slicing into {word_count} × 11-bit chunks... "
              f"{_c(C.GREEN, '✓')}")
        print(f"  {_c(C.BOLD, '[4]')} Mapping to BIP-39 wordlist... "
              f"{_c(C.GREEN, '✓')}")
        print(f"  {_c(C.BOLD, '[5]')} Verifying checksum... "
              f"{_c(C.GREEN, '✓ PASS') if r.valid else _c(C.RED, '✗ FAIL')}\n")

        results.append(r)

        # --- THE BIG DISPLAY ---
        display_words(r, idx=i + 1, total=n if n > 1 else None)

        # extra metadata
        print(f"\n  {_c(C.DIM, 'Entropy hex:  ')} {r.entropy_hex}")
        print(f"  {_c(C.DIM, 'Indices:      ')} {r.indices}")
        print(f"  {_c(C.DIM, 'Full phrase:  ')} {r.phrase}")
        print()

    # save to file if requested
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            for r in results:
                fh.write(r.phrase + "\n")
        print(_c(C.GREEN, f"[✓] Saved {len(results)} phrase(s) to {args.output}"))

    print(_c(C.CYAN + C.BOLD, "═" * 68))
    print(_c(C.CYAN + C.BOLD, f"  [✓] COMPLETE — {len(results)} phrase(s) generated"))
    print(_c(C.CYAN + C.BOLD, "═" * 68))
    return 0


# ============================================================
# SUBCOMMAND: generate  (non-start, quieter)
# ============================================================
def cmd_generate(args) -> int:
    if args.seed is not None:
        ent_bits, _ = VALID_WORD_COUNTS[args.words]
        try:
            raw = bytes.fromhex(args.seed)
        except ValueError:
            print(_c(C.RED, "[!] --seed is not valid hex"), file=sys.stderr)
            return 2
        if len(raw) * 8 != ent_bits:
            print(_c(C.RED, f"[!] --seed must be {ent_bits} bits; got {len(raw)*8}"),
                  file=sys.stderr)
            return 2

    if not args.quiet and not args.no_banner:
        print_banner()

    p = BIP39Pipeline()
    if args.seed is not None:
        results = [p.generate(args.words, entropy_hex=args.seed)]
    else:
        results = [p.generate(args.words) for _ in range(args.count)]

    if args.format == "json":
        print(json.dumps([r.to_dict() for r in results], indent=2))
    elif args.format == "csv":
        print("word_count,phrase,entropy_hex,valid")
        for r in results:
            print(f'{r.word_count},"{r.phrase}",{r.entropy_hex},{r.valid}')
    elif args.quiet:
        for r in results:
            print(r.phrase)
    else:
        for i, r in enumerate(results, 1):
            display_words(r, idx=i, total=len(results))
            if args.verbose:
                print(f"\n  entropy:  {r.entropy_hex}")
                print(f"  sha256:   {r.sha256_hex}")
                print(f"  checksum: {r.checksum_hex_bits}")
                print(f"  indices:  {r.indices}\n")

    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            if args.format == "json":
                fh.write(json.dumps([r.to_dict() for r in results], indent=2))
            else:
                for r in results:
                    fh.write(r.phrase + "\n")
        if not args.quiet:
            print(_c(C.GREEN, f"\n[✓] Written to {args.output}"))
    return 0


# ============================================================
# SUBCOMMAND: verify
# ============================================================
def cmd_verify(args) -> int:
    from .verifier import verify_phrase_detailed
    phrase = args.phrase.strip()
    if not phrase and args.file:
        phrase = Path(args.file).read_text(encoding="utf-8").strip()
    if not phrase:
        print(_c(C.RED, "[!] No phrase provided"), file=sys.stderr)
        return 2

    r = verify_phrase_detailed(phrase)

    if args.format == "json":
        print(json.dumps(r.to_dict(), indent=2))
        return 0 if r.valid else 1

    if r.valid:
        print(_c(C.GREEN + C.BOLD, "\n  ✓ VALID"))
        display_words_simple(r.words, r)
    else:
        print(_c(C.RED + C.BOLD, "\n  ✗ INVALID"))
        print(f"  Error: {r.error}")
        if r.unknown_words:
            print(f"  Unknown words: {', '.join(r.unknown_words)}")

    if not args.quiet:
        print(f"\n  Words:        {r.word_count}")
        print(f"  Entropy:      {r.entropy_bits} bits")
        print(f"  Entropy hex:  {r.entropy_hex or '—'}")
        print(f"  Checksum exp: {r.checksum_expected or '—'}")
        print(f"  Checksum act: {r.checksum_actual or '—'}")
    return 0 if r.valid else 1


def display_words_simple(words, verify_result):
    """Show words in box during verify."""
    border = "╔" + "═" * 66 + "╗"
    bottom = "╚" + "═" * 66 + "╝"
    print(_c(C.CYAN, border))
    for i, w in enumerate(words, 1):
        line = f" {i:>2}. {w}"
        print(_c(C.CYAN, "║") + _c(C.GREEN + C.BOLD, line.ljust(66)) + _c(C.CYAN, "║"))
    print(_c(C.CYAN, bottom))


# ============================================================
# SUBCOMMAND: watch
# ============================================================
def cmd_watch(args) -> int:
    from .watch import run_watch
    if not args.no_banner and not args.quiet:
        print_banner()
    return run_watch(
        word_count=args.words,
        duration=args.duration,
        target_count=args.count,
        quiet=args.quiet,
        verbose=args.verbose,
        output=args.output,
        stats_interval=args.stats_interval,
    )


# ============================================================
# SUBCOMMAND: benchmark
# ============================================================
def cmd_benchmark(args) -> int:
    from .benchmark import benchmark, benchmark_all, benchmark_components
    if args.components:
        print(_c(C.BOLD, "\nComponent timings (12-word)\n"))
        print(f"  {'Stage':<12} {'Time (µs)':>12}")
        print(f"  {'─'*12} {'─'*12}")
        for k, us in benchmark_components(args.count).items():
            print(f"  {k:<12} {us:>12.2f}")
        return 0
    results = benchmark_all(args.count) if args.all else [benchmark(args.words, args.count)]
    if args.format == "json":
        print(json.dumps([r.to_dict() for r in results], indent=2))
        return 0
    print(_c(C.BOLD, f"\nBenchmark — {args.count} phrases/run\n"))
    print(f"  {'Words':>6} {'Entropy':>9} {'Time':>10} {'Phrases/sec':>14} {'µs/ph':>10} {'MB/s':>8}")
    print(f"  {'─'*6} {'─'*9} {'─'*10} {'─'*14} {'─'*10} {'─'*8}")
    for r in results:
        print(f"  {r.word_count:>6} {r.entropy_bits:>7}b {r.total_seconds:>9.4f}s "
              f"{r.phrases_per_sec:>14,.0f} {r.us_per_phrase:>10.2f} "
              f"{r.bytes_per_sec/1e6:>8.2f}")
    print()
    return 0


# ============================================================
# PARSER
# ============================================================
def _add_generate_flags(p):
    p.add_argument("--words", type=int, default=12, choices=sorted(VALID_WORD_COUNTS))
    p.add_argument("--count", type=int, default=1)
    p.add_argument("--output", type=Path, default=None)
    p.add_argument("--format", choices=["text", "json", "csv"], default="text")
    p.add_argument("--quiet", action="store_true")
    p.add_argument("--verbose", action="store_true")
    p.add_argument("--no-banner", action="store_true")
    p.add_argument("--seed", type=str, default=None)


def build_parser():
    p = argparse.ArgumentParser(
        prog="bip39-forge",
        description="Automated BIP-39 mnemonic generator — v3.0",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  bip39-forge start                              ← THE STAR COMMAND
  bip39-forge start --words 24                   ← 24-word phrase
  bip39-forge start --words 12 --count 3         ← 3 phrases
  bip39-forge                                     ← quick default
  bip39-forge verify "abandon ability ..."       ← validate phrase
  bip39-forge watch --words 12 --duration 5      ← stress-test
  bip39-forge benchmark --all                    ← measure speed
        """,
    )
    p.add_argument("--version", action="version", version=f"bip39-forge {__version__}")
    sub = p.add_subparsers(dest="command", metavar="COMMAND")

    # ---- start ----
    s = sub.add_parser("start", aliases=["s", "run"],
                       help="Start the full calculation pipeline and display words")
    _add_generate_flags(s)
    s.set_defaults(func=cmd_start)

    # ---- generate ----
    g = sub.add_parser("generate", aliases=["gen", "g"],
                       help="Generate phrases (like start, quieter)")
    _add_generate_flags(g)
    g.set_defaults(func=cmd_generate)

    # ---- verify ----
    v = sub.add_parser("verify", aliases=["check", "v"],
                      
