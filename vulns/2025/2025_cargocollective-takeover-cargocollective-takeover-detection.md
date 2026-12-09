---
title: 'cargocollective-takeover: CargoCollective Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: cargocollective takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/cargocollective-takeover.yaml
biupoc_url: https://poc.biu.life/ti/2EmAsPCfUqfA-1XPqlTqwrHhDWKb3g1YeMaWbiGoEhV_5tP3XAOrsg6-KTJeV1wqAeQVCdsYJ7iJLtS0Sk3O0OYfxg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/cargo-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/cargo-takeover-detection.html
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/152
- https://vocal.media/01/how-i-found-a-potential-subdomain-takeover-using-subzy-and-cargo-collective
- https://s4e.io/tools/cargocollective-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/cargocollective-takeover.yaml
- https://labs.detectify.com/writeups/hostile-subdomain-takeover-using-heroku-github-desk-more/
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
---

# cargocollective-takeover: CargoCollective Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2EmAsPCfUqfA-1XPqlTqwrHhDWKb3g1YeMaWbiGoEhV_5tP3XAOrsg6-KTJeV1wqAeQVCdsYJ7iJLtS0Sk3O0OYfxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：cargocollective takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

CargoCollective takeover was detected.

## PoC

```yaml
id: cargocollective-takeover

info:
  name: CargoCollective Takeover Detection
  author: pdteam
  severity: high
  description: CargoCollective takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/152
  metadata:
    max-request: 1
  tags: takeover,cargocollective,vuln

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
          - '<div class="notfound">'
          - '404 Not Found<br>'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100da3d6c79cbe606c097a92630d1c6a6e0e7dce7d8fcff4abd882058afaea47e1a022039221e83201b7c197dc55a1977092a20ee60dbe727a14790511218e44a03fa9b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cargocollective-takeover-cargocollective-takeover-detection.yaml`](../../pocs/2025/2025_cargocollective-takeover-cargocollective-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/cargocollective-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/cargo-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/cargo-takeover-detection.html
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/152
- https://vocal.media/01/how-i-found-a-potential-subdomain-takeover-using-subzy-and-cargo-collective
- https://s4e.io/tools/cargocollective-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/cargocollective-takeover.yaml
- https://labs.detectify.com/writeups/hostile-subdomain-takeover-using-heroku-github-desk-more/
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
