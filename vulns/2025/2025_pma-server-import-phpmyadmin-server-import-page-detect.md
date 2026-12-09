---
title: 'pma-server-import: PhpMyAdmin Server Import Page - Detect'
cve: ''
severity: 高危
type: ''
vendor: phpmyadmin
product: phpmyadmin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmyadmin/phpmyadmin-server-import.yaml
biupoc_url: https://poc.biu.life/ti/b6ihhD2K7wSnJr_fMTgLJAiNBgwVOTDx12cwrc4CYx8plhs-0T1c7kRizXKT4lgd-bsWcrSEnkpz4uqBkmzy1f9CfkVJHlL4y3k
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/pma-server-import.yaml
---

# pma-server-import: PhpMyAdmin Server Import Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b6ihhD2K7wSnJr_fMTgLJAiNBgwVOTDx12cwrc4CYx8plhs-0T1c7kRizXKT4lgd-bsWcrSEnkpz4uqBkmzy1f9CfkVJHlL4y3k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：phpmyadmin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Multiple phpMyAdmin server import pages were detected.

## PoC

```yaml
id: pma-server-import

info:
  name: PhpMyAdmin Server Import Page - Detect
  author: Cristi vlad (@cristivlad25)
  severity: high
  description: Multiple phpMyAdmin server import pages were detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    max-request: 10
  tags: phpmyadmin,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"
    payloads:
      paths:
        - "/pma/server_import.php"
        - "/phpmyadmin/server_import.php"
        - "/db/server_import.php"
        - "/server_import.php"
        - "/PMA/server_import.php"
        - "/admin/server_import.php"
        - "/admin/pma/server_import.php"
        - "/phpMyAdmin/server_import.php"
        - "/admin/phpMyAdmin/server_import.php"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "File to import"

      - type: word
        part: body
        words:
          - "Location of the text file"
          - "Browse your computer"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c4eb0ceddd4f0c5dcce5b74554e2f7a6400b3daf6a6dc998a5294570ba9599a9022014a906930feedb314ef7f7ca695b01fa7fdd5729e8a941130a1fbf2699a270df:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pma-server-import-phpmyadmin-server-import-page-detect.yaml`](../../pocs/2025/2025_pma-server-import-phpmyadmin-server-import-page-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmyadmin/phpmyadmin-server-import.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/pma-server-import.yaml
