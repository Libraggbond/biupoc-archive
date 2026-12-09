---
title: 'godaddy-parked-domain: GoDaddy Parked Domain - Subdomain Takeover'
cve: ''
severity: 中危
type: ''
vendor: ''
product: GoDaddy
published: '2026-07-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/godaddy-parked-domain.yaml
biupoc_url: https://poc.biu.life/ti/fie74O6OZv30dv6aerATZIgwglyv3_NS8WLsRJZkpUPhtosHua43ENV6orgOZFZl5KXMmZBV-LwiVIjswZABsEBovtbxLnzbRjDfPQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/godaddy-parked-domain-subdomain-takeover_29428
- https://s4e.io/tools/godaddy-parked-domain-subdomain-takeover-5116
- https://projectdiscovery.io/nuclei
- https://fullhunt.io/
---

# godaddy-parked-domain: GoDaddy Parked Domain - Subdomain Takeover

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fie74O6OZv30dv6aerATZIgwglyv3_NS8WLsRJZkpUPhtosHua43ENV6orgOZFZl5KXMmZBV-LwiVIjswZABsEBovtbxLnzbRjDfPQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：GoDaddy
- **收录日期**：2026-07-09
- **PoC 状态**：Public

## 描述

Detects potential subdomain takeover when a subdomain's CNAME points to a domain that is parked or listed for sale on GoDaddy. An attacker could purchase the target domain and gain full control over the subdomain, enabling phishing, cookie theft, or malicious content serving.

## PoC

```yaml
id: godaddy-parked-domain

info:
  name: GoDaddy Parked Domain - Subdomain Takeover
  author: ritikchaddha
  severity: medium
  description: |
    Detects potential subdomain takeover when a subdomain's CNAME points to a domain that is parked or listed for sale on GoDaddy. An attacker could purchase the target domain and gain full control over the subdomain, enabling phishing, cookie theft, or malicious content serving.
  reference:
    - https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/10-Test_for_Subdomain_Takeover
    - https://cheatsheetseries.owasp.org/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.html
  classification:
    cwe-id: CWE-404
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:L/A:N
  metadata:
    max-request: 2
  tags: takeover,godaddy,parked-domain

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/lander"

    host-redirects: true
    max-redirects: 3
    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "parking-lander"
          - "window.LANDER_SYSTEM"
        condition: and

      - type: dsl
        dsl:
          - '!contains(host,"godaddy.com")'
          - '!contains(host,"afternic.com")'
          - '!contains(host,"wsimg.com")'
        condition: and
# digest: 4a0a0047304502202a872909c35154c289112fc9c931f872c510aa11db6786ccacfc16d1b6bc9a1a022100ab7ae924923a3ac15753e444d4eadfd25ac997f71c51c621a4d0de9a97e12bd3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_godaddy-parked-domain-godaddy-parked-domain-subdomain-takeover.yaml`](../../pocs/2026/2026_godaddy-parked-domain-godaddy-parked-domain-subdomain-takeover.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/godaddy-parked-domain.yaml
- https://pentest-tools.com/vulnerabilities-exploits/godaddy-parked-domain-subdomain-takeover_29428
- https://s4e.io/tools/godaddy-parked-domain-subdomain-takeover-5116
- https://projectdiscovery.io/nuclei
- https://fullhunt.io/
