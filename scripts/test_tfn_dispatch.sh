#!/usr/bin/env bash
# Dispatch tests for scripts/tfn: VERSION flags and the tfn link handoff.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TFN="${ROOT}/scripts/tfn"
BASE_PATH="/usr/bin:/bin"

fail() { echo "FAIL: $*" >&2; exit 1; }

unset TFN_LINK_KEY || true
bash -n "$TFN"

VERSION_EXPECTED="$(tr -d '\n\r' < "${ROOT}/VERSION")"
[[ -n "$VERSION_EXPECTED" ]] || fail "VERSION file is empty"

assert_eq() {
  [[ "$2" == "$3" ]] || fail "$1: got [$2] want [$3]"
}

out="$("$TFN" --version)"
assert_eq "--version" "$out" "$VERSION_EXPECTED"
lines="$(printf '%s\n' "$out" | wc -l | tr -d ' ')"
[[ "$lines" -eq 1 ]] || fail "--version should be one line, got ${lines}"

out="$("$TFN" -V)"
assert_eq "-V" "$out" "$VERSION_EXPECTED"

out="$("$TFN" version)"
first="$(printf '%s\n' "$out" | head -n 1)"
assert_eq "version" "$first" "tfn version: ${VERSION_EXPECTED}"
printf '%s\n' "$out" | grep -qx "repo: ValoLoco/task-force-null" \
  || fail "version missing repo line"

rc=0
err="$(PATH="$BASE_PATH" "$TFN" nosuch 2>&1)" || rc=$?
[[ "$rc" -eq 1 ]] || fail "unknown command exit ${rc}"
printf '%s\n' "$err" | grep -q "Unknown command: nosuch" || fail "unknown command message"

rc=0
err="$(PATH="$BASE_PATH" "$TFN" link </dev/null 2>&1)" || rc=$?
[[ "$rc" -eq 127 ]] || fail "missing tfn-link exit ${rc}: ${err}"
printf '%s\n' "$err" | grep -q "tfn-link is not installed" || fail "missing install message"
printf '%s\n' "$err" | grep -q "TFN_LINK_KEY" || fail "missing TFN_LINK_KEY hint"

WORKDIR="$(mktemp -d)"
trap 'rm -rf "$WORKDIR"' EXIT
BIN="${WORKDIR}/bin"
REC="${WORKDIR}/rec"
mkdir -p "$BIN" "$REC"

cat > "${BIN}/tfn-link" <<'EOF'
#!/bin/sh
rec="${TFN_TEST_RECORD:?}"
: > "${rec}/argv"
for a in "$@"; do
  printf '%s\n' "$a" >> "${rec}/argv"
done
if [ -n "${TFN_LINK_KEY+x}" ]; then
  printf '%s' "$TFN_LINK_KEY" > "${rec}/key"
  printf 'set\n' > "${rec}/key_state"
else
  printf 'unset\n' > "${rec}/key_state"
fi
# A terminal has no key on stdin. Reading it would wait forever.
if [ -t 0 ]; then
  : > "${rec}/stdin"
else
  cat > "${rec}/stdin" || true
fi
exit 0
EOF
chmod +x "${BIN}/tfn-link"

reset_rec() {
  rm -rf "$REC"
  mkdir -p "$REC"
}

argv_text() {
  if [[ -f "${REC}/argv" ]]; then
    cat "${REC}/argv"
  else
    printf '%s' ""
  fi
}

key_state() {
  tr -d '\n' < "${REC}/key_state"
}

key_value() {
  if [[ -f "${REC}/key" ]]; then
    cat "${REC}/key"
  else
    printf '%s' ""
  fi
}

# Run tfn with the fake runner. Extra env vars are the caller's prefix.
# Resets the record dir first so a refused exec leaves it empty.
run_ok() {
  reset_rec
  PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" "$@" \
    >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
}

KEY_HINT='hint: set TFN_LINK_KEY instead of --key; command-line keys are visible in the process list'

assert_hint() {
  assert_eq "$1 hint" "$(cat "${WORKDIR}/stderr")" "$KEY_HINT"
}

assert_no_hint() {
  [[ ! -s "${WORKDIR}/stderr" ]] || fail "$1 printed stderr: $(cat "${WORKDIR}/stderr")"
}

assert_key_off_argv() {
  local secret="$1"
  if argv_text | grep -F -x -e '--key' -e '-k' >/dev/null; then
    fail "key flag still on argv: $(argv_text)"
  fi
  if argv_text | grep -F -- "$secret" >/dev/null; then
    fail "key value leaked onto argv: $(argv_text)"
  fi
}

run_ok link status </dev/null
assert_eq "status argv" "$(argv_text)" "status"
assert_eq "status key" "$(key_state)" "unset"

printf 'not-a-key\n' | PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link status \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "status stdin argv" "$(argv_text)" "status"
assert_eq "status stdin key" "$(key_state)" "unset"
assert_eq "status leftover stdin" "$(cat "${REC}/stdin")" "not-a-key"

run_ok link stop </dev/null
assert_eq "stop argv" "$(argv_text)" "stop"

run_ok link link --debug </dev/null
assert_eq "link link argv" "$(argv_text)" $'link\n--debug'

run_ok link --help </dev/null
assert_eq "link help argv" "$(argv_text)" "--help"

printf 'tfn_helpstdin\n' | PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link --help \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "help does not read stdin" "$(cat "${REC}/stdin")" "tfn_helpstdin"
assert_eq "help key" "$(key_state)" "unset"

TFN_LINK_KEY="tfn_fromenv" run_ok link --foreground --relay-url "http://127.0.0.1:9" </dev/null
assert_eq "env argv" "$(argv_text)" $'link\n--foreground\n--relay-url\nhttp://127.0.0.1:9'
assert_eq "env key" "$(key_value)" "tfn_fromenv"
assert_key_off_argv "tfn_fromenv"
assert_no_hint "env"

reset_rec
printf 'tfn_fromstdin\n' | PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "stdin argv" "$(argv_text)" "link"
assert_eq "stdin key" "$(key_value)" "tfn_fromstdin"
[[ ! -s "${REC}/stdin" ]] || fail "stdin key was also left for the runner"
assert_key_off_argv "tfn_fromstdin"
assert_no_hint "stdin"

reset_rec
printf 'tfn_cr\r\n' | PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "crlf key" "$(key_value)" "tfn_cr"

reset_rec
printf '  tfn_ws  \n' | PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "trimmed key" "$(key_value)" "tfn_ws"

reset_rec
printf '%s' "tfn_nonewline" | PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "no-newline key" "$(key_value)" "tfn_nonewline"

reset_rec
printf '' | PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "empty stdin key" "$(key_state)" "unset"
assert_eq "empty stdin argv" "$(argv_text)" "link"

reset_rec
printf '   \n' | PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "blank stdin key" "$(key_state)" "unset"

reset_rec
printf 'tfn_fromstdin\nextra\n' | TFN_LINK_KEY="tfn_fromenv" PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "env wins" "$(key_value)" "tfn_fromenv"
assert_eq "env leaves stdin" "$(cat "${REC}/stdin")" $'tfn_fromstdin\nextra'
assert_no_hint "env over stdin"

reset_rec
printf 'tfn_fromstdin\n' | TFN_LINK_KEY="" PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "empty env falls through" "$(key_value)" "tfn_fromstdin"

reset_rec
TFN_LINK_KEY="tfn_fromenv" PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link --key '' \
  </dev/null >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "empty --key keeps env" "$(key_value)" "tfn_fromenv"
assert_eq "empty --key argv" "$(argv_text)" "link"
assert_key_off_argv "tfn_fromenv"
assert_hint "empty --key"

reset_rec
TFN_LINK_KEY="tfn_fromenv" PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link --key '   ' \
  </dev/null >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "blank --key keeps env" "$(key_value)" "tfn_fromenv"
assert_eq "blank --key argv" "$(argv_text)" "link"
assert_key_off_argv "tfn_fromenv"
assert_hint "blank --key"

reset_rec
printf 'tfn_fromstdin\n' | TFN_LINK_KEY='   ' PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "blank env uses stdin" "$(key_value)" "tfn_fromstdin"
assert_eq "blank env argv" "$(argv_text)" "link"
[[ ! -s "${REC}/stdin" ]] || fail "blank env left the stdin key for the runner"
assert_no_hint "blank env"

reset_rec
PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link --key tfn_fromflag --foreground \
  </dev/null >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "--key argv" "$(argv_text)" $'link\n--foreground'
assert_eq "--key value" "$(key_value)" "tfn_fromflag"
assert_key_off_argv "tfn_fromflag"
assert_hint "--key"

reset_rec
PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link -k tfn_fromk --relay-url "http://127.0.0.1:9" \
  </dev/null >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "-k argv" "$(argv_text)" $'link\n--relay-url\nhttp://127.0.0.1:9'
assert_eq "-k value" "$(key_value)" "tfn_fromk"
assert_key_off_argv "tfn_fromk"
assert_hint "-k"

reset_rec
PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link --key=tfn_eq \
  </dev/null >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "--key= argv" "$(argv_text)" "link"
assert_eq "--key= value" "$(key_value)" "tfn_eq"
assert_key_off_argv "tfn_eq"
assert_hint "--key="

reset_rec
PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link -ktfn_attached \
  </dev/null >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "-kVALUE argv" "$(argv_text)" "link"
assert_eq "-kVALUE value" "$(key_value)" "tfn_attached"
assert_key_off_argv "tfn_attached"
assert_hint "-kVALUE"

reset_rec
printf 'tfn_fromstdin\n' | TFN_LINK_KEY="tfn_fromenv" PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link --key tfn_fromflag \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "--key beats env and stdin" "$(key_value)" "tfn_fromflag"
assert_eq "--key leaves stdin" "$(cat "${REC}/stdin")" "tfn_fromstdin"
assert_eq "--key beats argv" "$(argv_text)" "link"
assert_key_off_argv "tfn_fromflag"
assert_key_off_argv "tfn_fromenv"
assert_key_off_argv "tfn_fromstdin"
assert_hint "--key over env"

reset_rec
printf 'tfn_fromstdin\n' | TFN_LINK_KEY="tfn_fromenv" PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link -k tfn_fromk \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "-k beats env and stdin" "$(key_value)" "tfn_fromk"
assert_eq "-k leaves stdin" "$(cat "${REC}/stdin")" "tfn_fromstdin"
assert_key_off_argv "tfn_fromk"
assert_hint "-k over env"

reset_rec
printf 'tfn_fromstdin\n' | PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link status --key tfn_secret \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "status --key argv" "$(argv_text)" $'link\nstatus'
assert_eq "status --key value" "$(key_value)" "tfn_secret"
assert_eq "status --key leaves stdin" "$(cat "${REC}/stdin")" "tfn_fromstdin"
assert_key_off_argv "tfn_secret"
assert_hint "status --key"

for flag in -h --version -V; do
  reset_rec
  printf 'tfn_flagstdin\n' | PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link "$flag" \
    >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
  assert_eq "${flag} argv" "$(argv_text)" "$flag"
  assert_eq "${flag} key" "$(key_state)" "unset"
  assert_eq "${flag} stdin" "$(cat "${REC}/stdin")" "tfn_flagstdin"
done

reset_rec
printf 'not-a-key\n' | PATH="${BIN}:${BASE_PATH}" TFN_TEST_RECORD="$REC" "$TFN" link stop \
  >"${WORKDIR}/stdout" 2>"${WORKDIR}/stderr"
assert_eq "stop stdin argv" "$(argv_text)" "stop"
assert_eq "stop stdin key" "$(key_state)" "unset"
assert_eq "stop leftover stdin" "$(cat "${REC}/stdin")" "not-a-key"

rc=0
err="$(PATH="$BASE_PATH" "$TFN" link --key tfn_secret </dev/null 2>&1)" || rc=$?
[[ "$rc" -eq 127 ]] || fail "missing tfn-link with --key exit ${rc}: ${err}"
printf '%s\n' "$err" | grep -qx "$KEY_HINT" || fail "missing tfn-link with --key omitted the hint"
if printf '%s\n' "$err" | grep -F -- "tfn_secret" >/dev/null; then
  fail "missing tfn-link with --key leaked the key"
fi

# A terminal stdin must not block waiting for a key.
python3 - "$ROOT" "$BIN" "$REC" <<'PY'
import os
import pty
import sys
import time

root, bin_dir, rec = sys.argv[1:4]
env = os.environ.copy()
env["PATH"] = bin_dir + os.pathsep + "/usr/bin:/bin"
env["TFN_TEST_RECORD"] = rec
env.pop("TFN_LINK_KEY", None)

# Drop any record from the previous case.
for name in os.listdir(rec):
    os.unlink(os.path.join(rec, name))

pid, fd = pty.fork()
if pid == 0:
    os.execvpe(os.path.join(root, "scripts/tfn"), ["tfn", "link"], env)
    os._exit(127)

deadline = time.time() + 3
status = None
while time.time() < deadline:
    wpid, status = os.waitpid(pid, os.WNOHANG)
    if wpid == pid:
        break
    time.sleep(0.05)
else:
    os.kill(pid, 9)
    os.waitpid(pid, 0)
    sys.stderr.write("tty link timed out (stdin read blocked)\n")
    sys.exit(1)

os.close(fd)
if os.WIFEXITED(status) and os.WEXITSTATUS(status) == 0:
    sys.exit(0)
sys.stderr.write("tty link failed\n")
sys.exit(1)
PY
assert_eq "tty argv" "$(argv_text)" "link"
assert_eq "tty key" "$(key_state)" "unset"

echo "test_tfn_dispatch: ok"
