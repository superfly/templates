#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-2.10.2}"
PORT=7860
ROOT="$HOME/pdf2zh"
VENV="$ROOT/venv-$VERSION"
CONFIG="$HOME/.config/pdf2zh/config.v3.toml"

if [ ! -x "$VENV/bin/pdf2zh_next" ]; then
  rm -rf "$VENV"
  uv venv --quiet --seed --python 3.13 "$VENV"
  "$VENV/bin/pip" install -q --upgrade pip
  "$VENV/bin/pip" install -q "pdf2zh-next==$VERSION"
fi
mkdir -p "$ROOT/work"

if [ ! -f "$CONFIG" ]; then
  : "${OPENAI_API_KEY:?Pass OPENAI_API_KEY, the key of the AI provider}"
  export OPENAI_API_KEY OPENAI_API_BASE_URL="${OPENAI_API_BASE_URL:-https://api.openai.com/v1}"
  export MODEL="gpt-6-luna"
  case "$OPENAI_API_BASE_URL" in
    https://openrouter.ai/*) MODEL="openai/$MODEL" ;;
  esac
  install -d -m 700 "$(dirname "$CONFIG")"
  "$VENV/bin/python" - "$CONFIG" <<'EOF'
import os
import sys

import tomlkit

settings = {
    "openai": True,
    "openai_detail": {
        "openai_model": os.environ["MODEL"],
        "openai_base_url": os.environ["OPENAI_API_BASE_URL"],
        "openai_api_key": os.environ["OPENAI_API_KEY"],
        "openai_timeout": "600",
    },
    "openaicompatible_detail": {"openai_compatible_timeout": "600"},
    "aliyundashscope_detail": {"aliyun_dashscope_timeout": "600"},
    "gui_settings": {
        "enabled_services": "OpenAI,OpenAICompatible,DeepL,DeepSeek,Gemini,Grok,Groq,"
        "AzureOpenAI,Azure,AliyunDashScope,QwenMt,ModelScope,Zhipu,SiliconFlow,"
        "TencentMechineTranslation",
    },
}
with open(sys.argv[1], "w", encoding="utf-8") as f:
    tomlkit.dump(settings, f)
EOF
fi

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$ROOT/work" \
  --cmd "$VENV/bin/pdf2zh_next" --args "--gui,--server-port,$PORT"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 180); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/"; then
    echo "PDFMathTranslate $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "PDFMathTranslate $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "PDFMathTranslate did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
