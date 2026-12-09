---
title: 'misconfigured-concrete5: Misconfigured Concrete5'
cve: ''
severity: 低危
type: ''
vendor: ''
product: concrete5
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/misconfigured-concrete5.yaml
biupoc_url: https://poc.biu.life/ti/OYO_nM8ugpXxPcb_ZJwL7M5ig12sP7OtOYQZ17k0tsa3v5786Dj0f92t3NzjxEqDNS3SH2d0
references:
- https://s4e.io/tools/misconfigured-concrete5-configuration-disclosure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.8.4
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/misconfigured-concrete5.yaml
- https://www.exploit-db.com/exploits/40045
- https://www.securityweek.com/vulnerability-allowing-full-server-takeover-found-concrete5-cms/
- https://www.edgescan.com/vulnerabilities-discovered-in-concrete5-by-edgescan-researcher/
- https://securityaffairs.com/107294/security/concrete5-cms-rce.html
---

# misconfigured-concrete5: Misconfigured Concrete5

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OYO_nM8ugpXxPcb_ZJwL7M5ig12sP7OtOYQZ17k0tsa3v5786Dj0f92t3NzjxEqDNS3SH2d0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：concrete5
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Concrete5 CMS is misconfigured.

## PoC

```yaml
id: misconfigured-concrete5

info:
  name: Misconfigured Concrete5
  author: pdteam
  severity: low
  description: Concrete5 CMS is misconfigured.
  metadata:
    max-request: 1
  tags: misconfig,concrete,cms,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2
    matchers:
      - type: word
        part: body
        words:
          - 'concrete5 has encountered an issue'
# digest: 4a0a004730450220154ff8045b6dcc6da77a892b0be7d8b397f5d7e875a3485876c2059137947c44022100f10b273e67778009f3f733aaa1b356d3969c4a2021c7dc5367dfc98c35612621:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_misconfigured-concrete5-misconfigured-concrete5.yaml`](../../pocs/2025/2025_misconfigured-concrete5-misconfigured-concrete5.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/misconfigured-concrete5.yaml
- https://s4e.io/tools/misconfigured-concrete5-configuration-disclosure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.8.4
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/misconfigured-concrete5.yaml
- https://www.exploit-db.com/exploits/40045
- https://www.securityweek.com/vulnerability-allowing-full-server-takeover-found-concrete5-cms/
- https://www.edgescan.com/vulnerabilities-discovered-in-concrete5-by-edgescan-researcher/
- https://securityaffairs.com/107294/security/concrete5-cms-rce.html
