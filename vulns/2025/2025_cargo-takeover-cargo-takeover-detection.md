---
title: 'cargo-takeover: cargo takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: cargo takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/cargo-takeover.yaml
biupoc_url: https://poc.biu.life/ti/DIg8KsQ2YOXahrn-sQ-mEmGFrW3aehRh6giVOZ9qSsRNoXNaCqgdX61dDWMkhnH8aHkfgdJI0w
references:
- https://beaglesecurity.com/blog/vulnerability/cargo-takeover-detection.html
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
- https://vocal.media/01/how-i-found-a-potential-subdomain-takeover-using-subzy-and-cargo-collective
- https://www.youtube.com/watch?v=gWWlXaeydUg
- https://monish-basaniwal.medium.com/how-i-found-my-first-subdomain-takeover-vulnerability-b7d5c17b61fd
- https://courses.stationx.net/courses/ethical-hacking-penetration-testing-bug-bounty-hunting-v2/lectures/28723290
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/152
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/cargo-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/cargo-takeover.yaml
- https://blacklanternsecurity.github.io/bbot/1.x/modules/nuclei/
- https://pypi.org/project/subdomain-takeover-tools/
---

# cargo-takeover: cargo takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DIg8KsQ2YOXahrn-sQ-mEmGFrW3aehRh6giVOZ9qSsRNoXNaCqgdX61dDWMkhnH8aHkfgdJI0w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：cargo takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

cargo takeover was detected.

## PoC

```yaml
id: cargo-takeover

info:
  name: cargo takeover detection
  author: pdteam
  severity: high
  description: cargo takeover was detected.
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
          - "If you're moving your domain away from Cargo you must make this configuration through your registrar's DNS control panel."

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022009fe2d1fd286ca507f483f064a13cdc4186ebd9f14700c74fa34da5e77a37b6f022100c4b78abed2f1f22a288d1b5bc3a6422943089f7d2dd77ed31c39808eff313be3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cargo-takeover-cargo-takeover-detection.yaml`](../../pocs/2025/2025_cargo-takeover-cargo-takeover-detection.yaml)


## 参考链接

- https://beaglesecurity.com/blog/vulnerability/cargo-takeover-detection.html
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
- https://vocal.media/01/how-i-found-a-potential-subdomain-takeover-using-subzy-and-cargo-collective
- https://www.youtube.com/watch?v=gWWlXaeydUg
- https://monish-basaniwal.medium.com/how-i-found-my-first-subdomain-takeover-vulnerability-b7d5c17b61fd
- https://courses.stationx.net/courses/ethical-hacking-penetration-testing-bug-bounty-hunting-v2/lectures/28723290
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/152
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/cargo-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/cargo-takeover.yaml
- https://blacklanternsecurity.github.io/bbot/1.x/modules/nuclei/
- https://pypi.org/project/subdomain-takeover-tools/
