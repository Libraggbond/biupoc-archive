---
title: 'tautulli-install: Tautulli - Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: tautulli
product: Tautulli
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/tautulli-install.yaml
biupoc_url: https://poc.biu.life/ti/eT3WQVmn7BECW2DLDDuZ6FHPE8ZFKoJhg630HVSol4hqxlzBE_adgWQ30G1q04qzJaYr0-L-A08j9rpwi5lW
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/Tautulli/Tautulli/wiki/Installation
- https://docs.tautulli.com/
- https://github.com/Tautulli/Tautulli/security
- https://nvd.nist.gov/vuln/detail/CVE-2025-58760
- https://tautulli.com/
- https://hub.docker.com/r/linuxserver/tautulli
- https://snapcraft.io/tautulli
---

# tautulli-install: Tautulli - Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eT3WQVmn7BECW2DLDDuZ6FHPE8ZFKoJhg630HVSol4hqxlzBE_adgWQ30G1q04qzJaYr0-L-A08j9rpwi5lW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Tautulli
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Tautulli is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: tautulli-install

info:
  name: Tautulli - Exposed Installation
  author: ritikchaddha
  severity: high
  description: Tautulli is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:tautulli:tautulli:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: tautulli
    product: tautulli
    shodan-query: title:"Tautulli - Welcome"
  tags: misconfig,tautulli,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/welcome"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Tautulli - Welcome'
          - 'Tautulli Setup Wizard'
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008e9052007d5b011de716e4c2aa8bbf04ce56746e89537a51ab64aa50a4871b7d022100c9fe116d8b4db016c4453ebe6b4596b4f0f7ec95646072974536f3b458927198:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tautulli-install-tautulli-exposed-installation.yaml`](../../pocs/2025/2025_tautulli-install-tautulli-exposed-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/tautulli-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/Tautulli/Tautulli/wiki/Installation
- https://docs.tautulli.com/
- https://github.com/Tautulli/Tautulli/security
- https://nvd.nist.gov/vuln/detail/CVE-2025-58760
- https://tautulli.com/
- https://hub.docker.com/r/linuxserver/tautulli
- https://snapcraft.io/tautulli
