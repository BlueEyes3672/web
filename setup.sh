#!/usr/bin/env bash
# Setup môi trường LaptopExpertSystem cho member mới.
# Cách dùng:  chmod +x setup.sh && ./setup.sh
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

MYSQL_HOST="${MYSQL_HOST:-127.0.0.1}"
MYSQL_PORT="${MYSQL_PORT:-3306}"
MYSQL_USER="${MYSQL_USER:-laptop}"
MYSQL_PASSWORD="${MYSQL_PASSWORD:-laptop}"
MYSQL_DATABASE="${MYSQL_DATABASE:-laptop_expert}"

export MYSQL_HOST MYSQL_PORT MYSQL_USER MYSQL_PASSWORD MYSQL_DATABASE

echo "==> Project: $ROOT"

# --- Python ---
if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: Cần python3. Cài Python 3.10+ rồi chạy lại."
  exit 1
fi

echo "==> Python: $(python3 --version)"

if [[ ! -d .venv ]]; then
  echo "==> Tạo virtualenv .venv"
  python3 -m venv .venv
fi

# shellcheck disable=SC1091
source .venv/bin/activate
python -m pip install --upgrade pip >/dev/null
echo "==> Cài dependencies"
pip install -r requirements.txt

# --- MySQL helpers ---
mysql_ready() {
  python - <<'PY'
import sys
import pymysql
import config

try:
    conn = pymysql.connect(
        host=config.MYSQL_HOST,
        port=config.MYSQL_PORT,
        user=config.MYSQL_USER,
        password=config.MYSQL_PASSWORD,
        database=config.MYSQL_DATABASE,
        connect_timeout=3,
    )
    conn.close()
except Exception as exc:
    print(exc, file=sys.stderr)
    sys.exit(1)
sys.exit(0)
PY
}

wait_for_mysql() {
  local tries="${1:-40}"
  local i
  echo "==> Chờ MySQL sẵn sàng (${MYSQL_HOST}:${MYSQL_PORT})..."
  for ((i = 1; i <= tries; i++)); do
    if mysql_ready 2>/dev/null; then
      echo "==> MySQL OK"
      return 0
    fi
    sleep 2
  done
  echo "ERROR: MySQL chưa sẵn sàng sau $((tries * 2))s."
  return 1
}

have_docker() {
  command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1
}

setup_mysql_docker() {
  echo "==> Dùng Docker Compose cho MySQL"
  if docker compose version >/dev/null 2>&1; then
    docker compose up -d
  else
    docker-compose up -d
  fi
  wait_for_mysql 60
}

setup_mysql_local() {
  echo "==> Không có Docker — thử MySQL local"

  local mysql_bin=""
  if command -v mysql >/dev/null 2>&1; then
    mysql_bin="$(command -v mysql)"
  elif [[ -x /opt/homebrew/opt/mysql/bin/mysql ]]; then
    mysql_bin="/opt/homebrew/opt/mysql/bin/mysql"
  elif [[ -x /usr/local/opt/mysql/bin/mysql ]]; then
    mysql_bin="/usr/local/opt/mysql/bin/mysql"
  fi

  if [[ -z "$mysql_bin" ]]; then
    echo "ERROR: Không tìm thấy Docker lẫn mysql client."
    echo "  Cài một trong hai:"
    echo "    - Docker Desktop, rồi chạy lại ./setup.sh"
    echo "    - brew install mysql && brew services start mysql"
    exit 1
  fi

  if command -v brew >/dev/null 2>&1; then
    brew services start mysql >/dev/null 2>&1 || true
  fi

  echo "==> Tạo database/user (mysql root @ localhost, không password)"
  "$mysql_bin" -u root <<SQL
CREATE DATABASE IF NOT EXISTS ${MYSQL_DATABASE}
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER IF NOT EXISTS '${MYSQL_USER}'@'localhost' IDENTIFIED BY '${MYSQL_PASSWORD}';
CREATE USER IF NOT EXISTS '${MYSQL_USER}'@'%' IDENTIFIED BY '${MYSQL_PASSWORD}';
GRANT ALL ON ${MYSQL_DATABASE}.* TO '${MYSQL_USER}'@'localhost';
GRANT ALL ON ${MYSQL_DATABASE}.* TO '${MYSQL_USER}'@'%';
FLUSH PRIVILEGES;
SQL

  "$mysql_bin" -u root < "$ROOT/database/schema.sql"
  wait_for_mysql 30
}

# --- MySQL ---
if mysql_ready 2>/dev/null; then
  echo "==> MySQL đã sẵn sàng — bỏ qua khởi tạo server"
elif have_docker; then
  setup_mysql_docker
else
  setup_mysql_local
fi

# --- Seed ---
echo "==> Seed catalog từ knowledge/laptops.json"
python database/seed.py

echo
echo "============================================"
echo " Setup xong. Mở: http://127.0.0.1:5000"
echo " Health: curl -s http://127.0.0.1:5000/api/health"
echo " (Chỉ setup, không chạy app: SETUP_ONLY=1 bash setup.sh)"
echo "============================================"
echo

if [[ "${SETUP_ONLY:-0}" == "1" ]]; then
  echo "==> SETUP_ONLY=1 — dừng tại đây."
  exit 0
fi

echo "==> Chạy Flask..."
exec python app.py
