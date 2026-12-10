#!/bin/sh
set -eu
root=$(git rev-parse --show-toplevel)
git -C "$root" config --local core.hooksPath .githooks
printf '%s\n' '已启用本仓库的 Git 提交检查。'
