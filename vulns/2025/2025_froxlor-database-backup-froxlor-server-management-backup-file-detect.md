---
title: 'froxlor-database-backup: Froxlor Server Management Backup File - Detect'
cve: ''
severity: 中危
type: ''
vendor: froxlor
product: Froxlor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/froxlor-database-backup.yaml
biupoc_url: https://poc.biu.life/ti/4YOd3lRvN1iThI-eBNmnrGBKyQYRFu3b0uMg9Zb8ypWoeEJM1NYKyIeJj7HDHtLYkOC7JxdQYttHhUdJV3CV1nhCyOW9LtIzD0Nkxb_JiEzxQWh5F0GWYQ
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://forum.froxlor.org/index.php?/topic/19590-backups/
- https://docs.froxlor.org/latest/general/update-guide.html
- https://github.com/Froxlor/Froxlor/issues/734
- https://ssd-disclosure.com/ssd-advisory-froxlor-server-management-panel-file-upload-filter-bypass-and-rce/
- https://shells.systems/froxlor-v2-0-6-remote-command-execution-cve-2023-0315/
- https://docs.froxlor.org/latest/user-guide/extras/
- https://github.com/Esonhugh/Nuclei-Template-Backup/blob/Backup/TEMPLATES-STATS.md
- https://www.exploit-db.com/exploits/37725
---

# froxlor-database-backup: Froxlor Server Management Backup File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4YOd3lRvN1iThI-eBNmnrGBKyQYRFu3b0uMg9Zb8ypWoeEJM1NYKyIeJj7HDHtLYkOC7JxdQYttHhUdJV3CV1nhCyOW9LtIzD0Nkxb_JiEzxQWh5F0GWYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Froxlor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Froxlor Server Management backup file was detected.

## PoC

```yaml
id: froxlor-database-backup

info:
  name: Froxlor Server Management Backup File - Detect
  author: tess
  severity: medium
  description: Froxlor Server Management backup file was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:froxlor:froxlor:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Froxlor Server Management Panel"
    product: froxlor
    vendor: froxlor
  tags: froxlor,backup,exposure,disclosure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/froxlor.sql'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "DROP TABLE IF EXISTS"
          - "CREATE TABLE"
          - "PRIMARY KEY"
        condition: and

      - type: word
        part: header
        words:
          - "application/sql"
          - "application/x-sql"
          - "application/octet-stream"
          - "text/plain"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a0047304502202ee5d76cc50b2f5eb45c2d2097b25f8f28085e36b3941e9c471f2565e6e45bec0221009e1c15667de36bffb3a82bc81681dc40831eed5a6054fa20e650c215fd2e38b3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_froxlor-database-backup-froxlor-server-management-backup-file-detect.yaml`](../../pocs/2025/2025_froxlor-database-backup-froxlor-server-management-backup-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/froxlor-database-backup.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://forum.froxlor.org/index.php?/topic/19590-backups/
- https://docs.froxlor.org/latest/general/update-guide.html
- https://github.com/Froxlor/Froxlor/issues/734
- https://ssd-disclosure.com/ssd-advisory-froxlor-server-management-panel-file-upload-filter-bypass-and-rce/
- https://shells.systems/froxlor-v2-0-6-remote-command-execution-cve-2023-0315/
- https://docs.froxlor.org/latest/user-guide/extras/
- https://github.com/Esonhugh/Nuclei-Template-Backup/blob/Backup/TEMPLATES-STATS.md
- https://www.exploit-db.com/exploits/37725
