---
title: 'phalcon-framework-source: Phalcon Framework - Source Code Leakage'
cve: ''
severity: 高危
type: ''
vendor: ''
product: phalcon-framework-source
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/phalcon-framework-source.yaml
biupoc_url: https://poc.biu.life/ti/iv8eq8ywBTfzZdGQJkEi934Sxgi8DSDWF6V6_35tqLonHgCd9ydpvSX5DpcGxdCpqSM60s3f96TQVkqu2ls2OJQgAZ7_MmWCAEDX
references:
- https://s4e.io/tools/phalcon-framework-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.5
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/configs/phalcon-framework-source.yaml
---

# phalcon-framework-source: Phalcon Framework - Source Code Leakage

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iv8eq8ywBTfzZdGQJkEi934Sxgi8DSDWF6V6_35tqLonHgCd9ydpvSX5DpcGxdCpqSM60s3f96TQVkqu2ls2OJQgAZ7_MmWCAEDX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：phalcon-framework-source
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Phalcon Framework source code was discovered.

## PoC

```yaml
id: phalcon-framework-source

info:
  name: Phalcon Framework - Source Code Leakage
  author: philippedelteil
  severity: high
  description: Phalcon Framework source code was discovered.
  metadata:
    max-request: 1
  tags: exposure,debug,phalcon,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/anything_here"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Phalcon Framework"
          - "AnythingHereController"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502200a3a93bff904f4450e6dbe1327400fc9365ccd697749713e95f38b664c570d16022100e28d923ab6f6ecfb5fe9e0989088e82cd4fbc0739e049ed6c71d0f14189aada2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phalcon-framework-source-phalcon-framework-source-code-leakage.yaml`](../../pocs/2025/2025_phalcon-framework-source-phalcon-framework-source-code-leakage.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/phalcon-framework-source.yaml
- https://s4e.io/tools/phalcon-framework-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.5
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/configs/phalcon-framework-source.yaml
