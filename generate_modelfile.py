#!/usr/bin/env python3
"""Minimal zero-dependency CLI to generate an Ollama Modelfile."""

import argparse


def build_modelfile(
    base_model: str,
    system_prompt: str = "",
    temperature: float | None = None,
    top_p: float | None = None,
    num_ctx: int | None = None,
    repeat_penalty: float | None = None,
    template: str = "",
) -> str:
    lines: list[str] = [f"FROM {base_model.strip()}"]

    if temperature is not None:
        lines.append(f"PARAMETER temperature {temperature}")
    if top_p is not None:
        lines.append(f"PARAMETER top_p {top_p}")
    if num_ctx is not None:
        lines.append(f"PARAMETER num_ctx {num_ctx}")
    if repeat_penalty is not None:
        lines.append(f"PARAMETER repeat_penalty {repeat_penalty}")

    if system_prompt.strip():
        escaped_sys = system_prompt.strip().replace('"""', '\\"""')
        lines.append(f'SYSTEM """\n{escaped_sys}\n"""')

    if template.strip():
        escaped_tpl = template.strip().replace('"""', '\\"""')
        lines.append(f'TEMPLATE """\n{escaped_tpl}\n"""')

    return "\n\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a clean Ollama Modelfile from CLI flags."
    )
    parser.add_argument(
        "--from",
        dest="base_model",
        default="qwen2.5:7b-instruct",
        help="Base model tag in Ollama (default: qwen2.5:7b-instruct)",
    )
    parser.add_argument("--system", default="", help="System prompt instruction")
    parser.add_argument("--temperature", type=float, default=0.7, help="Sampling temperature")
    parser.add_argument("--top-p", type=float, default=0.9, help="Top-p nucleus sampling")
    parser.add_argument("--num-ctx", type=int, default=4096, help="Context window size")
    parser.add_argument("--repeat-penalty", type=float, default=1.1, help="Repeat penalty")
    parser.add_argument("--template", default="", help="Optional custom Go template")
    parser.add_argument("-o", "--output", default="", help="Optional output file path (e.g., Modelfile)")
    args = parser.parse_args()

    content = build_modelfile(
        base_model=args.base_model,
        system_prompt=args.system,
        temperature=args.temperature,
        top_p=args.top_p,
        num_ctx=args.num_ctx,
        repeat_penalty=args.repeat_penalty,
        template=args.template,
    )

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(content)
    else:
        print(content, end="")


if __name__ == "__main__":
    main()
