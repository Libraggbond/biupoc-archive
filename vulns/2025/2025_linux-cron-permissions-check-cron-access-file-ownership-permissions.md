---
title: 'linux-cron-permissions-check: Cron Access File Ownership & Permissions'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Cron
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-cron-permissions-check.yaml
biupoc_url: https://poc.biu.life/ti/pKgmu3txdKYhyW9AvI4idIbuMs65SzAMxkV02kvaFo7OfhjIA_2LYp1koSNGbOAmowf0ttCpxosmH0vtmlUEW7vuDp_HX0IGt65mS5vPGwC5AQZPbQ
references:
- https://superuser.com/questions/1258227/cron-to-check-and-fix-all-root-file-permissions
- https://serverfault.com/questions/274434/cron-permission-denied-on-everything
- https://unix.stackexchange.com/questions/38963/etc-crontab-permissions
- https://docs.datadoghq.com/security/default_rules/def-000-qy1/
- https://wafatech.sa/blog/linux/linux-security/enforcing-file-permissions-in-cron-jobs-for-enhanced-security/
- https://unix.stackexchange.com/questions/272860/what-are-the-filesystem-permissions-for-a-cron-job
- https://oneuptime.com/blog/post/2026-03-02-how-to-run-cron-jobs-with-specific-user-permissions-on-ubuntu/view
- https://juggernaut-sec.com/cron-jobs-lpe/
- https://www.redhat.com/en/blog/linux-file-permissions-explained
- https://patel-world.medium.com/the-lazy-admins-guide-to-automating-linux-file-permissions-with-scripts-and-cron-33c284820b3d
---

# linux-cron-permissions-check: Cron Access File Ownership & Permissions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pKgmu3txdKYhyW9AvI4idIbuMs65SzAMxkV02kvaFo7OfhjIA_2LYp1koSNGbOAmowf0ttCpxosmH0vtmlUEW7vuDp_HX0IGt65mS5vPGwC5AQZPbQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Cron
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

/etc/cron.allow and /etc/cron.deny (if present) were required to be owned by root (UID 0) with strict 640 permissions.If neither file existed, only the root user could use cron, which was considered the safe default behavior.

## PoC

```yaml
id: linux-cron-permissions-check

info:
  name: Cron Access File Ownership & Permissions
  author: songyaeji
  severity: high
  description: |
    /etc/cron.allow and /etc/cron.deny (if present) were required to be owned by root (UID 0) with strict 640 permissions.If neither file existed, only the root user could use cron, which was considered the safe default behavior.
  reference:
    - https://isms.kisa.or.kr
  tags: local,linux,audit,kisa,compliance

self-contained: true

code:
  - engine:
      - bash
    source: |
      result=""

      check_file() {
        file=$1
        if [ -f "$file" ]; then
          owner=$(stat -c "%u" "$file")   # numeric UID
          perm=$(stat -c "%a" "$file")   # permissions
          if [ "$owner" -ne 0 ] || [ "$perm" -ne 640 ]; then
            result+="[WARN] $file misconfigured\n"
          fi
        fi
      }

      check_file /etc/cron.allow
      check_file /etc/cron.deny

      if [ -n "$result" ]; then
        echo -e "$result"
      else
        if [ ! -f /etc/cron.allow ] && [ ! -f /etc/cron.deny ]; then
          echo "[OK] no cron access files found (default safe behavior)"
        else
          echo "[OK] cron files properly configured"
        fi
      fi

    matchers:
      - type: word
        part: response
        words:
          - "[WARN] /etc/cron.allow misconfigured"
          - "[WARN] /etc/cron.deny misconfigured"
# digest: 490a004630440220180a1385922d6792b7c466fde7a1f487c47fe0525a02e7adf73eea1cc50e8d100220684a7e5fd3ca7898c61cde73008a3725f8753709b7ea323a254b27a075c3ff1f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-cron-permissions-check-cron-access-file-ownership-permissions.yaml`](../../pocs/2025/2025_linux-cron-permissions-check-cron-access-file-ownership-permissions.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-cron-permissions-check.yaml
- https://superuser.com/questions/1258227/cron-to-check-and-fix-all-root-file-permissions
- https://serverfault.com/questions/274434/cron-permission-denied-on-everything
- https://unix.stackexchange.com/questions/38963/etc-crontab-permissions
- https://docs.datadoghq.com/security/default_rules/def-000-qy1/
- https://wafatech.sa/blog/linux/linux-security/enforcing-file-permissions-in-cron-jobs-for-enhanced-security/
- https://unix.stackexchange.com/questions/272860/what-are-the-filesystem-permissions-for-a-cron-job
- https://oneuptime.com/blog/post/2026-03-02-how-to-run-cron-jobs-with-specific-user-permissions-on-ubuntu/view
- https://juggernaut-sec.com/cron-jobs-lpe/
- https://www.redhat.com/en/blog/linux-file-permissions-explained
- https://patel-world.medium.com/the-lazy-admins-guide-to-automating-linux-file-permissions-with-scripts-and-cron-33c284820b3d
