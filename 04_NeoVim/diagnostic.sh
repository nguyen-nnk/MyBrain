#!/usr/bin/env bash
# MyBrain / 04_NeoVim — read-only diagnostic for macOS Apple Silicon.
# Usage (from repository root): bash 04_NeoVim/diagnostic.sh
# No sudo, installations, file modifications, network requests or uploads.

set -u

section() {
  printf '\n=== %s ===\n' "$1"
}

check_tool() {
  local tool="$1"
  local location
  if location="$(command -v "$tool" 2>/dev/null)"; then
    printf '[OK]      %-15s %s\n' "$tool" "$location"
  else
    printf '[MISSING] %-15s %s\n' "$tool" "not found in PATH"
  fi
}

first_line() {
  local cmd="$1"
  if command -v "$cmd" >/dev/null 2>&1; then
    "$cmd" --version 2>&1 | sed -n '1p'
  else
    printf 'not installed / not in PATH\n'
  fi
}

section "SYSTEM"
printf 'Architecture: %s\n' "$(uname -m)"
printf 'OS:           %s\n' "$(uname -s)"
if command -v sw_vers >/dev/null 2>&1; then
  sw_vers
fi
printf 'Shell:        %s\n' "${SHELL:-unknown}"
printf 'TERM:         %s\n' "${TERM:-unset}"

section "NEOVIM"
check_tool nvim
if command -v nvim >/dev/null 2>&1; then
  nvim --version | sed -n '1,3p'
fi
printf 'Expected config: %s\n' "$HOME/.config/nvim"
if [ -d "$HOME/.config/nvim" ]; then
  printf 'Config directory exists. Entries (names only):\n'
  ls -A "$HOME/.config/nvim"
else
  printf 'Config directory not found (Neovim can still run with defaults).\n'
fi

section "BUILD / DEBUG TOOLCHAIN"
for tool in clang clang++ g++ gcc make lldb file otool nm; do
  check_tool "$tool"
done
printf '\nCompiler identity (g++ on macOS can be Clang):\n'
first_line clang++
first_line g++

section "EDITOR SUPPORT"
for tool in clangd rg tree-sitter git brew; do
  check_tool "$tool"
done
printf '\nVersions:\n'
printf 'clangd:      '; first_line clangd
printf 'ripgrep:     '; first_line rg
printf 'tree-sitter: '; first_line tree-sitter

section "SAFE NEXT STEPS"
printf '%s\n' '1. Open stock editor: nvim --clean'
printf '%s\n' '2. In Neovim: :checkhealth'
printf '%s\n' "3. In Neovim: :echo stdpath('config')"
printf '%s\n' '4. Practice: nvim main.cpp'
printf '\nDone. This script has not edited your files or configuration.\n'
