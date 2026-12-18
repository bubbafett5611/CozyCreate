#!/usr/bin/env bash
# QUEST_TEST_SERVER=<dir> [JAVA=<java 17>] bash test.sh [quests_dir]
# Replaces the quests on a throwaway Forge test server (Windows, Git Bash), boots it, prints the FTB Quests log lines, stops it.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
Q="$(cd "${1:-$HERE/../../config/ftbquests/quests}" && pwd)" || exit 1
S="${QUEST_TEST_SERVER:?set QUEST_TEST_SERVER to a throwaway Forge test server folder}"
JAVA="${JAVA:-java}"
cd "$S" || exit 1
ARGS=$(ls libraries/net/minecraftforge/forge/*/win_args.txt 2>/dev/null | head -1)
[ -n "$ARGS" ] || { echo "no Forge server found in $S"; exit 1; }
mkdir -p config/ftbquests
[ "$Q" = "$PWD/config/ftbquests/quests" ] && { echo "quests_dir is the test server's own copy"; exit 1; }
rm -rf config/ftbquests/quests && cp -r "$Q" config/ftbquests/quests
LOG=qtest.log; : > "$LOG"
coproc SRV { exec "$JAVA" @user_jvm_args.txt "@$ARGS" nogui > "$LOG" 2>&1; }
PID=$SRV_PID; exec 3>&"${SRV[1]}"
STATUS=TIMEOUT
for _ in $(seq 180); do
  sleep 5
  grep -q "Done (" "$LOG" && { STATUS=BOOTED; break; }
  kill -0 "$PID" 2>/dev/null || { STATUS=DIED; break; }
done
[ "$STATUS" = BOOTED ] && { sleep 5; echo stop >&3; }
for _ in $(seq 24); do kill -0 "$PID" 2>/dev/null || break; sleep 5; done
kill -9 "$PID" 2>/dev/null   # only the server started above
echo "$STATUS"
grep -E "\[FTB Quests/\]|(ERROR|WARN|Exception).*([Qq]uest)" "$LOG" | head -40
[ "$STATUS" = BOOTED ]
