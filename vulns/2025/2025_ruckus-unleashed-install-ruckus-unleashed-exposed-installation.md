---
title: 'ruckus-unleashed-install: Ruckus Unleashed Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Ruckus Unleashed
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ruckus-unleashed-install.yaml
biupoc_url: https://poc.biu.life/ti/rDYyfPNyw-KYchsX4umJdyFjo6WkG3IT71EnablL9zqV0babkfofSk7dyWrJ-ih-jdiJTIEFsNyNbDiQR4d-CKuAJp_KSVR6
references:
- https://mygit.osfipin.com/release/128888642
- https://www.scribd.com/document/750003702/nykaa
- https://nguvu.org/wi-fi/ruckus-unleashed-setup/
- https://support.ruckuswireless.com/documents/4416
- https://www.blackwiredesigns.com/ruckus-101-v2/unleashed-getting-started/
- https://www.derekseaman.com/2025/05/part-1-ruckus-unleashed-200-18-best-practices-guide.html
- https://community.ruckuswireless.com/t5/RUCKUS-Support-for-Lennar-Homes/how-do-i-set-up-my-Ruckus-Unleashed-for-the-first-time-from-the/m-p/73164
- https://docs.commscope.com/bundle/unleashed-200.16-troublshootingref/page/GUID-CE73C941-021E-4D96-8EE0-884222D1A74E.html
---

# ruckus-unleashed-install: Ruckus Unleashed Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rDYyfPNyw-KYchsX4umJdyFjo6WkG3IT71EnablL9zqV0babkfofSk7dyWrJ-ih-jdiJTIEFsNyNbDiQR4d-CKuAJp_KSVR6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Ruckus Unleashed
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ruckus Unleashed is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: ruckus-unleashed-install

info:
  name: Ruckus Unleashed Exposed Installation
  author: ritikchaddha
  severity: high
  description: Ruckus Unleashed is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Setup Wizard" html:"/ruckus"
  tags: misconfig,ruckus,unleashed,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin/wizard.jsp"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Setup Wizard'
          - '/ruckus'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022070f35760fb7fbe160499a532f3ff5b2a316212acfe827cf3c910e240d85e6aed02204695f4c8d3660d9d81961c188209ece80cad02913f72a6a2c28f5a4cf89519e3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ruckus-unleashed-install-ruckus-unleashed-exposed-installation.yaml`](../../pocs/2025/2025_ruckus-unleashed-install-ruckus-unleashed-exposed-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ruckus-unleashed-install.yaml
- https://mygit.osfipin.com/release/128888642
- https://www.scribd.com/document/750003702/nykaa
- https://nguvu.org/wi-fi/ruckus-unleashed-setup/
- https://support.ruckuswireless.com/documents/4416
- https://www.blackwiredesigns.com/ruckus-101-v2/unleashed-getting-started/
- https://www.derekseaman.com/2025/05/part-1-ruckus-unleashed-200-18-best-practices-guide.html
- https://community.ruckuswireless.com/t5/RUCKUS-Support-for-Lennar-Homes/how-do-i-set-up-my-Ruckus-Unleashed-for-the-first-time-from-the/m-p/73164
- https://docs.commscope.com/bundle/unleashed-200.16-troublshootingref/page/GUID-CE73C941-021E-4D96-8EE0-884222D1A74E.html
