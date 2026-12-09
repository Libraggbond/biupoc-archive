---
title: 'etc-services-permission-check: /etc/services Permission Check'
cve: ''
severity: 高危
type: ''
vendor: ''
product: etc-services
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/etc-services-permission-check.yaml
biupoc_url: https://poc.biu.life/ti/ILzhh-wq00xKHlnC-vRNMuUWrg8CDr-La-Tn72pCCVT-Fh6sNi6idPJGYWsEDa2HhnsxXQVUOjQDeZJ2KRgKCOFP71nr
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/projectdiscovery/nuclei-templates
---

# etc-services-permission-check: /etc/services Permission Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ILzhh-wq00xKHlnC-vRNMuUWrg8CDr-La-Tn72pCCVT-Fh6sNi6idPJGYWsEDa2HhnsxXQVUOjQDeZJ2KRgKCOFP71nr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：etc-services
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The /etc/services file was not owned by root or had excessive permissions,allowing attackers to alter port assignments to redirect services or open unauthorized ports.

## PoC

```yaml
id: etc-services-permission-check

info:
  name: /etc/services Permission Check
  author: songyaeji
  severity: high
  description: |
    The /etc/services file was not owned by root or had excessive permissions,allowing attackers to alter port assignments to redirect services or open unauthorized ports.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,code,audit,compliance,local

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      stat -c "%U %G %a" /etc/services 2>/dev/null || echo "not-found"

    matchers:
      - type: regex
        part: response
        regex:
          - '^root\s+root\s+(600|640|644)$'
# digest: 490a0046304402206191a33140f6b945e840ee4d9ffc8ab2021e2fb4da77355e420c2ae192895e160220129ec14176286e2173c8832a4de3c139824553af5b3b2b0f641be80a15384865:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_etc-services-permission-check-etc-services-permission-check.yaml`](../../pocs/2025/2025_etc-services-permission-check-etc-services-permission-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/etc-services-permission-check.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/projectdiscovery/nuclei-templates
