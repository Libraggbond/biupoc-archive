---
title: 'teamwork-takeover: Teamwork Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Teamwork
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/teamwork-takeover.yaml
biupoc_url: https://poc.biu.life/ti/E2WZwo2P3K9SoqeAOBN79m9V64x_AZdJYZ9UtrTXFsw2nPEi9gZUdWvjWC9S65n3HwPp8OXr5EJe3Vw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/teamwork-takeover.yaml
- https://kresec.medium.com/subdomain-takeover-via-teamwork-com-1454b553710c
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/ping-0day/templates/blob/main/teamwork-takeover.yaml
- https://x.com/7h3h4ckv157/status/1722542039634727215
---

# teamwork-takeover: Teamwork Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E2WZwo2P3K9SoqeAOBN79m9V64x_AZdJYZ9UtrTXFsw2nPEi9gZUdWvjWC9S65n3HwPp8OXr5EJe3Vw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Teamwork
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Teamwork takeover was detected.

## PoC

```yaml
id: teamwork-takeover

info:
  name: Teamwork Takeover Detection
  author: pdteam
  severity: high
  description: Teamwork takeover was detected.
  metadata:
    max-request: 1
  tags: takeover,teamwork,vuln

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
          - "Oops - We didn't find your site."

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100abf1dd565bbda828a211cf255b4c561188011487dd7e8f3f32dcf79e44788cac0220429de5305c1211e51a1bde041632ce5b6edefabe039bc98811b65b9eb9e5b54b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_teamwork-takeover-teamwork-takeover-detection.yaml`](../../pocs/2025/2025_teamwork-takeover-teamwork-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/teamwork-takeover.yaml
- https://kresec.medium.com/subdomain-takeover-via-teamwork-com-1454b553710c
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/ping-0day/templates/blob/main/teamwork-takeover.yaml
- https://x.com/7h3h4ckv157/status/1722542039634727215
