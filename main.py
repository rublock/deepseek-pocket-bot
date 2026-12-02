# Set DEEPSEEK_API_KEY to your API key before running this example.
import readline  # noqa: F401
import sys
from pathlib import Path
import yaml
from openai import OpenAI

sys.stdin.reconfigure(encoding="utf-8", errors="replace")

config_path = Path(".local.yml")
if not config_path.exists():
    raise FileNotFoundError(
        ".local.yml not found. Copy local.example.yml to .local.yml and add your API key."
    )

with config_path.open("r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

ds = config["deepseek"]

client = OpenAI(
    api_key=ds["api_key"],
    base_url=ds["base_url"],
    timeout=60.0,
)

messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

print("Chat started. Type 'exit' to quit.\n")

while True:
    user_prompt = input("You: ").strip()

    if not user_prompt:
        continue
    if user_prompt.lower() in {"exit", "quit"}:
        print("Bye!")
        break

    messages.append({"role": "user", "content": user_prompt})

    response = client.chat.completions.create(
        model=ds["model"],
        messages=messages,
        max_tokens=4096,
        temperature=0,
        stream=False,
        extra_body={"thinking": {"type": "disabled"}},
    )

    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})

    print(f"\nDeepSeek: {reply}\n")
    print(f"[Tokens used: {response.usage.total_tokens}]\n")
