---
title: 'posteio-installer: First Poste.io Configuration Installation Wizard'
cve: ''
severity: 高危
type: ''
vendor: ''
product: posteio-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/posteio-installer.yaml
biupoc_url: https://poc.biu.life/ti/zbuDSTlGTyxv9aH7ezPjJ2iesU2AvADuNeI9hsfA-38oGzzsmtkCg3k2MGS3sTlf0ZbbEhm03gugdIR3zy-Qv8A7XFyFZ1XqJMQP24D0Mxg
references:
- https://poste.io/
- https://poste.io/doc/getting-started
- https://help.time4vps.com/en/articles/374799-how-to-create-a-mail-server-using-poste-io-on-debian-ubuntu
- https://support.websoft9.com/en/docs/posteio
- https://thehost.ua/en/wiki/technology/soft/poste-installation
- https://www.cloudrocket.at/posts/self-hosted-mail-server-with-poste.io-and-nginx/
- https://poste.io/open
- https://hackmd.io/@bBW5a5ZTRsKdHV0ulL3BPA/ry7BizOJK
- https://dev.to/bigbangsocial/fast-guide-install-caprover-posteio-mail-server-in-5-minutes-on-ubuntu-vps-or-localhost-5gna
- https://mattlapaglia.com/self-hosted-email-server-with-unraid-and-poste-io/
---

# posteio-installer: First Poste.io Configuration Installation Wizard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zbuDSTlGTyxv9aH7ezPjJ2iesU2AvADuNeI9hsfA-38oGzzsmtkCg3k2MGS3sTlf0ZbbEhm03gugdIR3zy-Qv8A7XFyFZ1XqJMQP24D0Mxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：posteio-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Poste.io is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: posteio-installer

info:
  name: First Poste.io Configuration Installation Wizard
  author: ritikchaddha
  severity: high
  description: Poste.io is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Initial server configuration"
  tags: misconfig,exposure,install,poste,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin/install/server"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Initial server configuration"
          - "Generate</button>"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402203d600b39b1e1c62a3ded3426a4bb998cb0a5ebcb957f3a8d87739238353087a70220577abf909ee3b469be0ec9f0ccdcba4a19fa243417cba4051a1bf0e2cd2a774d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_posteio-installer-first-poste-io-configuration-installation-wizard.yaml`](../../pocs/2025/2025_posteio-installer-first-poste-io-configuration-installation-wizard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/posteio-installer.yaml
- https://poste.io/
- https://poste.io/doc/getting-started
- https://help.time4vps.com/en/articles/374799-how-to-create-a-mail-server-using-poste-io-on-debian-ubuntu
- https://support.websoft9.com/en/docs/posteio
- https://thehost.ua/en/wiki/technology/soft/poste-installation
- https://www.cloudrocket.at/posts/self-hosted-mail-server-with-poste.io-and-nginx/
- https://poste.io/open
- https://hackmd.io/@bBW5a5ZTRsKdHV0ulL3BPA/ry7BizOJK
- https://dev.to/bigbangsocial/fast-guide-install-caprover-posteio-mail-server-in-5-minutes-on-ubuntu-vps-or-localhost-5gna
- https://mattlapaglia.com/self-hosted-email-server-with-unraid-and-poste-io/
