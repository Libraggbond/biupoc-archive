---
title: 'ventrilo-config: Ventrilo Configuration File - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ventrilo-config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ventrilo-config.yaml
biupoc_url: https://poc.biu.life/ti/laSKYpuFYk1bjneIPv9p4vru6ZH4SCbncGZszLEIGTRexMQ6gsWNE4tdWxoQ5yNI0aEHFpJDfDCzjKyLcQArrbLgsFA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ventrilo-config.yaml
- https://github.com/geeknik/the-nuclei-templates/blob/main/ventrilo-config.yaml
- https://github.com/damon-sec/Nuclei-templates-Collection/blob/main/ventrilo-config.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/NightRang3r/misc_nuclei_templates/blob/main/ventrilo-config.yaml
- https://github.com/ping-0day/templates/blob/main/ventrilo-config.yaml
- https://www.ventrilo.com/setup.php
---

# ventrilo-config: Ventrilo Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/laSKYpuFYk1bjneIPv9p4vru6ZH4SCbncGZszLEIGTRexMQ6gsWNE4tdWxoQ5yNI0aEHFpJDfDCzjKyLcQArrbLgsFA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ventrilo-config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ventrilo configuration file was detected, The file discloses the application's Adminpassword and Password.

## PoC

```yaml
id: ventrilo-config

info:
  name: Ventrilo Configuration File - Detect
  author: geeknik
  severity: high
  description: |
    Ventrilo configuration file was detected, The file discloses the application's Adminpassword and Password.
  reference:
    - https://www.ventrilo.com/setup.php
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
  tags: ventrilo,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ventrilo_srv.ini"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "[Server]"
          - "Name"
          - "Phonetic"
        condition: and

      - type: word
        part: header
        words:
          - "text/plain"

      - type: status
        status:
          - 200
# digest: 490a004630440220439ddd92c023b5f729250c6053f631041901ae98cb3dade5bb0c0f22d2222d6b022063a33efeb16147a2c0f6cf5afe0a4e620a239379d939587e1ade9c720ef2e933:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ventrilo-config-ventrilo-configuration-file-detect.yaml`](../../pocs/2025/2025_ventrilo-config-ventrilo-configuration-file-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ventrilo-config.yaml
- https://github.com/geeknik/the-nuclei-templates/blob/main/ventrilo-config.yaml
- https://github.com/damon-sec/Nuclei-templates-Collection/blob/main/ventrilo-config.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/NightRang3r/misc_nuclei_templates/blob/main/ventrilo-config.yaml
- https://github.com/ping-0day/templates/blob/main/ventrilo-config.yaml
- https://www.ventrilo.com/setup.php
