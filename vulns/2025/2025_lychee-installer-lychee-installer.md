---
title: 'lychee-installer: Lychee Installer'
cve: ''
severity: 高危
type: ''
vendor: lycheeorg
product: Lychee Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/lychee-installer.yaml
biupoc_url: https://poc.biu.life/ti/8mie5waz4oSDc47YbzsHOxgcLKUpypj2YqnxV0q9jZpB33uJYrB0utzS9BN_30L7
references:
- https://github.com/LycheeOrg/Lychee
- https://github.com/LycheeOrg/Lychee.deb
- https://github.com/electerious/Lychee
- https://mango3d.io/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/lychee-installer.yaml
- https://www.portfolio.nemusg.com/
- https://github.com/LycheeOrg/Lychee/issues/881
- https://hub.docker.com/r/lycheeorg/lychee
- https://www.sectorlink.com/cloud/applications/lychee
- https://www.kualo.com/webhosting/lychee-hosting
---

# lychee-installer: Lychee Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8mie5waz4oSDc47YbzsHOxgcLKUpypj2YqnxV0q9jZpB33uJYrB0utzS9BN_30L7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Lychee Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Lychee is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: lychee-installer

info:
  name: Lychee Installer
  author: DhiyaneshDk
  severity: high
  description: Lychee is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:lycheeorg:lychee:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: lycheeorg
    product: lychee
    shodan-query: html:"Lychee-installer"
  tags: misconfig,lychee,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Lychee Installer'

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f9788736d862e96dcde624abc8ca06c5c7989c9fab982cf82ef37ec42697e2f7022005f6313d4d839450fd099a400a67f58284f31c8a75dda10d21199912fee85240:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lychee-installer-lychee-installer.yaml`](../../pocs/2025/2025_lychee-installer-lychee-installer.yaml)


## 参考链接

- https://github.com/LycheeOrg/Lychee
- https://github.com/LycheeOrg/Lychee.deb
- https://github.com/electerious/Lychee
- https://mango3d.io/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/lychee-installer.yaml
- https://www.portfolio.nemusg.com/
- https://github.com/LycheeOrg/Lychee/issues/881
- https://hub.docker.com/r/lycheeorg/lychee
- https://www.sectorlink.com/cloud/applications/lychee
- https://www.kualo.com/webhosting/lychee-hosting
