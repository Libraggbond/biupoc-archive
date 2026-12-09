---
title: 'poste-io-installer: Poste.io - Installer'
cve: ''
severity: 高危
type: ''
vendor: analogic
product: Poste io installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/poste-io-installer.yaml
biupoc_url: https://poc.biu.life/ti/IntKqI2VXkIkrcCQpxZmNaA1h37QNkN8Z5Vfad05ITD0Ms15fumCUP1AtHTfXCipBR5ERusa2w
references:
- https://poste.io/
- https://poste.io/open
- https://hub.docker.com/r/analogic/poste.io/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/poste-io-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://poste.io/doc/getting-started
- https://github.com/dirtsimple/poste.io
- https://thehost.ua/en/wiki/technology/soft/poste-installation
---

# poste-io-installer: Poste.io - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IntKqI2VXkIkrcCQpxZmNaA1h37QNkN8Z5Vfad05ITD0Ms15fumCUP1AtHTfXCipBR5ERusa2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Poste io installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Poste.io is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: poste-io-installer

info:
  name: Poste.io - Installer
  author: DhiyaneshDK
  severity: high
  description: |
    Poste.io is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:analogic:poste.io:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: analogic
    product: poste.io
    fofa-query: body="Initial server configuration"
  tags: misconfig,exposure,poste-io,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin/install/server"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Initial server configuration'
          - 'poste'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a004630440220681252738fff845c3716d6f13cba078e0bbfb975a41da3208b35c18e4d5493fe02200352a33b967ba41e9d59f60630f6e9996fa23ff4b4b6df98ee715303f47b11cf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_poste-io-installer-poste-io-installer.yaml`](../../pocs/2025/2025_poste-io-installer-poste-io-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/poste-io-installer.yaml
- https://poste.io/
- https://poste.io/open
- https://hub.docker.com/r/analogic/poste.io/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/poste-io-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://poste.io/doc/getting-started
- https://github.com/dirtsimple/poste.io
- https://thehost.ua/en/wiki/technology/soft/poste-installation
