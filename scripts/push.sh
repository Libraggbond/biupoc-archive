#!/usr/bin/env bash
# Commit the archive in batches and push each batch, so no single push is huge.
set -euo pipefail
cd "$(dirname "$0")/.."

commit_batch() {
  local msg="$1"; shift
  git add "$@" 2>/dev/null || true
  if git diff --cached --quiet; then
    echo "skip (nothing staged): $msg"
    return
  fi
  git commit -q -m "$msg"
  echo "== commit: $msg"
  git push -q origin main
  echo "   pushed $(git rev-parse --short HEAD) ($(git show --stat --oneline HEAD | tail -1))"
}

commit_batch "data: 1999-2019 年漏洞记录与 PoC" \
  vulns/1999 vulns/2000 vulns/2001 vulns/2002 vulns/2003 vulns/2004 vulns/2005 \
  vulns/2006 vulns/2007 vulns/2008 vulns/2009 vulns/2010 vulns/2011 vulns/2012 \
  vulns/2013 vulns/2014 vulns/2015 vulns/2016 vulns/2017 vulns/2018 vulns/2019 \
  pocs/1999 pocs/2000 pocs/2001 pocs/2002 pocs/2003 pocs/2004 pocs/2005 \
  pocs/2006 pocs/2007 pocs/2008 pocs/2009 pocs/2010 pocs/2011 pocs/2012 \
  pocs/2013 pocs/2014 pocs/2015 pocs/2016 pocs/2017 pocs/2018 pocs/2019

commit_batch "data: 2020-2023 年漏洞记录与 PoC" \
  vulns/2020 vulns/2021 vulns/2022 vulns/2023 pocs/2020 pocs/2021 pocs/2022 pocs/2023

commit_batch "data: 2024 年漏洞记录与 PoC" vulns/2024 pocs/2024
commit_batch "data: 2025 年漏洞记录与 PoC" vulns/2025 pocs/2025
commit_batch "data: 2026 年漏洞记录与 PoC" vulns/2026 pocs/2026
commit_batch "data: 无发布日期记录" vulns/unknown pocs/unknown
commit_batch "data: 全量索引、统计与 README" data README.md

echo
echo "--- git log ---"
git log --oneline
echo "--- remote ---"
git status -sb | head -2
