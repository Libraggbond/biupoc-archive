---
title: 'appveyor-configuration-file: AppVeyor Configuration Page - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: AppVeyor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/appveyor-configuration-file.yaml
biupoc_url: https://poc.biu.life/ti/C3HbWTIA7O4LoSGDdwmlKgP1RJrfjjPC7y4slfkhXYzHuohmMey-pVm-EScS0o3GLZsEg9lglbXOxGFvWgsOHEMHAxudAEyN4Go8XMo
references:
- https://www.appveyor.com/docs/build-configuration/
- https://www.appveyor.com/docs/appveyor-yml/
- https://www.appveyor.com/docs/server/configuration/
- https://help.appveyor.com/discussions/questions/34177-appveyor-configuration-file-schema
- https://www.appveyor.com/docs/
- https://github.com/bjorn/appveyor-website/blob/master/NJekyll/site/docs/build-configuration.md
---

# appveyor-configuration-file: AppVeyor Configuration Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C3HbWTIA7O4LoSGDdwmlKgP1RJrfjjPC7y4slfkhXYzHuohmMey-pVm-EScS0o3GLZsEg9lglbXOxGFvWgsOHEMHAxudAEyN4Go8XMo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：AppVeyor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

AppVeyor configuration page was detected.

## PoC

```yaml
id: appveyor-configuration-file

info:
  name: AppVeyor Configuration Page - Detect
  author: DhiyaneshDk
  severity: medium
  description: AppVeyor configuration page was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"appveyor.yml"
  tags: config,exposure,devops,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.appveyor.yml"
      - "{{BaseURL}}/appveyor.yml"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "install:"
          - "test_script:"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204c2e3b5613dd63074e76140681c559af0a8539b24bd9fc1365fdc490892e0da2022100a0d04068e7414417a24f6da070bd8d6d0c0225b5848588c6ab7ba0fa02e86b37:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_appveyor-configuration-file-appveyor-configuration-page-detect.yaml`](../../pocs/2025/2025_appveyor-configuration-file-appveyor-configuration-page-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/appveyor-configuration-file.yaml
- https://www.appveyor.com/docs/build-configuration/
- https://www.appveyor.com/docs/appveyor-yml/
- https://www.appveyor.com/docs/server/configuration/
- https://help.appveyor.com/discussions/questions/34177-appveyor-configuration-file-schema
- https://www.appveyor.com/docs/
- https://github.com/bjorn/appveyor-website/blob/master/NJekyll/site/docs/build-configuration.md
