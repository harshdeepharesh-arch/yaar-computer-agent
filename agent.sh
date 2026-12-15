#!/usr/bin/env bash
# Yaar Computer Agent — Bash (Linux/macOS) version, by Harshdeep Singh.
# Chalana: bash agent.sh   |   bash agent.sh info
info() { echo "OS: $(uname -s) $(uname -r) | Cores: $(nproc 2>/dev/null || sysctl -n hw.ncpu) | Disk free: $(df -h "$HOME" | awk 'NR==2{print $4}') | Home: $HOME"; }
do_task() {
  local head="${1%% *}" rest="${1#* }"; [ "$rest" = "$1" ] && rest=""
  case "$(echo "$head" | tr '[:upper:]' '[:lower:]')" in
    info) info ;;
    shell) case "$rest" in *"rm -rf"*|*shutdown*|*mkfs*) echo "Rok diya — khatarnak command.";; *) eval "$rest";; esac ;;
    open) if [ "$(uname)" = "Darwin" ]; then open -a "$rest"; else (nohup $rest >/dev/null 2>&1 &); fi; echo "$rest khola" ;;
    web) if [ "$(uname)" = "Darwin" ]; then open "$rest"; else xdg-open "$rest" >/dev/null 2>&1; fi; echo "Browser me khola: $rest" ;;
    ls) ls -1 "${rest:-.}" ;;
    read) head -c 4000 "${rest/#\~/$HOME}" ;;
    *) echo "Try karo: info | shell <command> | open <app> | web <url> | ls <folder> | read <file>" ;;
  esac
}
echo "🤖 Yaar Computer Agent (Bash) — $(info)"
if [ $# -gt 0 ]; then do_task "$*"; exit 0; fi
while true; do
  printf "\nTask> "; read -r t || break
  case "$t" in exit|quit|band) break;; esac
  do_task "$t"
done
