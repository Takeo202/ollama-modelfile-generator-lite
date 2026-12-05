# ollama-modelfile-generator-lite

Minimal, zero-dependency Python CLI utility to generate valid Ollama `Modelfile` configurations (`FROM`, `SYSTEM`, `PARAMETER`, and `TEMPLATE` directives) ready for `ollama create`.

> **Need visual parameter tuning, preset templates & one-click Modelfile export?**  
> Try the zero-install browser interface on **[AIANDIA Ollama Modelfile Generator](https://www.aiandia.com/en/applications/generateur-modelfile-ollama/)**.

## Quick Start

```bash
python generate_modelfile.py --from qwen2.5:7b-instruct --system "You are a concise technical editor." --temperature 0.3 --num-ctx 4096 > Modelfile
