#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-2.4.9}"
PORT=8080
APP="$HOME/invoiceshelf"
INI="$HOME/.config/invoiceshelf"
export PHP_INI_SCAN_DIR=":$INI"

sudo apt-get update -qq
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq php8.5-cli php8.5-sqlite3 php8.5-mbstring php8.5-xml \
  php8.5-curl php8.5-gd php8.5-intl php8.5-bcmath php8.5-zip unzip >/dev/null

mkdir -p "$INI"
cat > "$INI/invoiceshelf.ini" <<INI
display_errors = Off
error_reporting = E_ALL & ~E_DEPRECATED
memory_limit = 256M
upload_max_filesize = 20M
post_max_size = 20M
INI

if [ "$(head -n 1 "$APP/version.md" 2>/dev/null)" != "$VERSION" ]; then
  TMP=$(mktemp -d)
  curl -fsSL -o "$TMP/app.zip" "https://github.com/InvoiceShelf/InvoiceShelf/releases/download/$VERSION/InvoiceShelf.zip"
  unzip -q "$TMP/app.zip" -d "$TMP"
  if [ -d "$APP" ]; then
    rm -rf "$TMP/InvoiceShelf/storage"
    mv "$APP/storage" "$APP/.env" "$TMP/InvoiceShelf/"
    rm -rf "$APP"
  fi
  mv "$TMP/InvoiceShelf" "$APP"
  rm -rf "$TMP"
fi

cd "$APP"
mkdir -p storage/app/public storage/framework/cache/data storage/framework/sessions storage/framework/views storage/logs bootstrap/cache
DB="$APP/storage/app/database.sqlite"
[ -f "$DB" ] || cp database/stubs/sqlite.empty.db "$DB"

if [ ! -f .env ]; then
  HOST="${PUBLIC_URL#https://}"
  HOST="${HOST%%/*}"
  sed -e "s|^APP_KEY=.*|APP_KEY=|" -e "s|^APP_URL=.*|APP_URL=$PUBLIC_URL|" -e "s|^DB_DATABASE=.*|DB_DATABASE=$DB|" \
    -e "s|^SESSION_DOMAIN=.*|SESSION_DOMAIN=$HOST|" .env.example > .env
  echo "SANCTUM_STATEFUL_DOMAINS=$HOST" >> .env
  php artisan key:generate --force -n >/dev/null
fi
php artisan storage:link --force -n >/dev/null
if php artisan migrate:status -n >/dev/null 2>&1; then
  php artisan migrate --force -n >/dev/null
fi
php artisan optimize:clear -n >/dev/null

STARTED="$(date +%s)"
for svc in http scheduler; do sprite-env services delete "$svc" >/dev/null 2>&1 || true; done
sprite-env services create scheduler --dir "$APP" --env "PHP_INI_SCAN_DIR=$PHP_INI_SCAN_DIR" \
  --cmd php --args "artisan,schedule:work" --no-stream >/dev/null
sprite-env services create http --http-port "$PORT" --dir "$APP" --env "PHP_INI_SCAN_DIR=$PHP_INI_SCAN_DIR,PHP_CLI_SERVER_WORKERS=4" \
  --cmd php --args "artisan,serve,--host=0.0.0.0,--port=$PORT,--no-reload" --no-stream >/dev/null
sleep 2
for svc in scheduler http; do sprite-env services restart "$svc" >/dev/null; done

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 120); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/"; then
    echo "InvoiceShelf $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "InvoiceShelf $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "InvoiceShelf did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
