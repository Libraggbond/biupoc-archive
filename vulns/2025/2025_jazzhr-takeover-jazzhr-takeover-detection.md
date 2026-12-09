---
title: 'jazzhr-takeover: jazzhr takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: jazzhr
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/jazzhr-takeover.yaml
biupoc_url: https://poc.biu.life/ti/Lqr18DSXdodiKZuPxAS_vLevMOLB7abQlFa5fnwf-KTBHhdhn8BsB8BjVSf2Q9ZjARtAGasZ_aw
references:
- https://github.com/ping-0day/templates/blob/main/Nuclei/jazzhr-takeover.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/subscan/web/jazzhr-takeover.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://github.com/projectdiscovery/nuclei-templates
- https://help.jazzhr.com/s/article/Security-Compliance-in-JazzHR
---

# jazzhr-takeover: jazzhr takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Lqr18DSXdodiKZuPxAS_vLevMOLB7abQlFa5fnwf-KTBHhdhn8BsB8BjVSf2Q9ZjARtAGasZ_aw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：jazzhr
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

jazzhr takeover was detected.

## PoC

```yaml
id: jazzhr-takeover

info:
  name: jazzhr takeover detection
  author: pdteam
  severity: high
  description: jazzhr takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz
  metadata:
    max-request: 1
  tags: takeover,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        words:
          - This account no longer active

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a0046304402205775292b6efe0da82b72dd931887adac28402a3dfe81dc03541b6674cccbbb5d0220427e3cd37b2c6ea060d79c2b878aa13f7d68b312bb2d8b7e36bbc226f0a3efa3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jazzhr-takeover-jazzhr-takeover-detection.yaml`](../../pocs/2025/2025_jazzhr-takeover-jazzhr-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/jazzhr-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/Nuclei/jazzhr-takeover.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/subscan/web/jazzhr-takeover.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://github.com/projectdiscovery/nuclei-templates
- https://help.jazzhr.com/s/article/Security-Compliance-in-JazzHR
