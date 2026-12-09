---
title: 'osticket-install: osTicket Installer Panel - Detect'
cve: ''
severity: 高危
type: ''
vendor: osticket
product: osticket
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/osticket/osticket-install.yaml
biupoc_url: https://poc.biu.life/ti/2Ie_mldyHtBhX0NlDzxAIK4dWMr2mcEh_GBb8W7C0M0guH2nH4bcKc8hfDC_DXLG2HwKKOYmoZFgkMWuVzKwPMd3Iw
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/osticket/osticket-install.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
---

# osticket-install: osTicket Installer Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2Ie_mldyHtBhX0NlDzxAIK4dWMr2mcEh_GBb8W7C0M0guH2nH4bcKc8hfDC_DXLG2HwKKOYmoZFgkMWuVzKwPMd3Iw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：osticket
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

osTicket installer panel was detected.

## PoC

```yaml
id: osticket-install

info:
  name: osTicket Installer Panel - Detect
  author: ritikchaddha
  severity: critical
  description: osTicket installer panel was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:H/A:H
    cvss-score: 9.4
    cwe-id: CWE-284
    cpe: cpe:2.3:a:osticket:osticket:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: osticket
    product: osticket
    shodan-query:
      - http.title:"osTicket Installer"
      - http.title:"osticket"
      - http.html:"powered by osticket"
      - http.title:"osticket installer"
    fofa-query:
      - body="powered by osticket"
      - title="osticket"
      - title="osticket installer"
    google-query:
      - intitle:"osticket"
      - intitle:"osticket installer"
  tags: panel,osticket,install,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/upload/setup/install.php"
      - "{{BaseURL}}/setup/install.php"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>osTicket Installer'

      - type: word
        part: body
        words:
          - 'already installed'
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022035d0e7dbba1784db12cb4fb7ced8fbd7bb5e203f3b99603d001c0b680ae3864d022100c9db677907c233439ef4a032b7e7a62cf887cf2675c1bcc4aa2c8f46fefb7868:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_osticket-install-osticket-installer-panel-detect.yaml`](../../pocs/2025/2025_osticket-install-osticket-installer-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/osticket/osticket-install.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/osticket/osticket-install.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
