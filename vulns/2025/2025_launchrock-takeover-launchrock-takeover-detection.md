---
title: 'launchrock-takeover: Launchrock Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Launchrock
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/launchrock-takeover.yaml
biupoc_url: https://poc.biu.life/ti/WiJyKcT5woxaJnoTbSeKoFzGtaxdGd50uqw38ajYxykLfsswZm_4OPHDaL-pw97N74ekgVUk6SPIOMNS7w
references:
- https://pentest-tools.com/vulnerabilities-exploits/launchrock-takeover_24776
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/74
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/launchrock-takeover.yaml
- https://www.tenable.com/plugins/was/114146
- https://github.com/ping-0day/templates/blob/main/Nuclei/launchrock-takeover.yaml
- https://www.launchrock.com/
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
---

# launchrock-takeover: Launchrock Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WiJyKcT5woxaJnoTbSeKoFzGtaxdGd50uqw38ajYxykLfsswZm_4OPHDaL-pw97N74ekgVUk6SPIOMNS7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Launchrock
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Launchrock takeover was detected.

## PoC

```yaml
id: launchrock-takeover

info:
  name: Launchrock Takeover Detection
  author: pdteam
  severity: high
  description: Launchrock takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/74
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
          - It looks like you may have taken a wrong turn somewhere. Don't worry...it happens to all of us.

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a004630440220469cd32775fb05207f3e6bc5778b8717faf7c47aaa49c48275f61a24b102cd7802202eed6c25eb5affb727703286605a42e62dc0c8a740f6d200954a6cfafdce8771:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_launchrock-takeover-launchrock-takeover-detection.yaml`](../../pocs/2025/2025_launchrock-takeover-launchrock-takeover-detection.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/launchrock-takeover_24776
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/74
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/launchrock-takeover.yaml
- https://www.tenable.com/plugins/was/114146
- https://github.com/ping-0day/templates/blob/main/Nuclei/launchrock-takeover.yaml
- https://www.launchrock.com/
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
