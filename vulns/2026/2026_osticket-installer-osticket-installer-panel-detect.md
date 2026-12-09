---
title: 'osticket-installer: osTicket Installer Panel - Detect'
cve: ''
severity: 高危
type: ''
vendor: osticket
product: osTicket
published: '2026-07-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/osticket-installer.yaml
biupoc_url: https://poc.biu.life/ti/KChIQOVC6DaFuwzluc6D_9YHw3hJiQHUDarc0EQu4TtxD9dc9pPeK0dBCJ63r9SQTv90MEvF8V1mSvxXc-mLOKaA2A
references:
- https://pentest-tools.com/vulnerabilities-exploits/osticket-installer-panel_29434
- http://docs.osticket.com/en/latest/Getting%20Started/Installation.html
- https://forum.osticket.com/d/7913-installation-help-walkthrough
- https://osticket.com/how-to-install-osticket-v1-12-windows-iis/
- https://forum.osticket.com/t/installation-and-setup-help
---

# osticket-installer: osTicket Installer Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KChIQOVC6DaFuwzluc6D_9YHw3hJiQHUDarc0EQu4TtxD9dc9pPeK0dBCJ63r9SQTv90MEvF8V1mSvxXc-mLOKaA2A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：osTicket
- **收录日期**：2026-07-09
- **PoC 状态**：Public

## 描述

osTicket installer panel was detected.

## PoC

```yaml
id: osticket-installer

info:
  name: osTicket Installer Panel - Detect
  author: ritikchaddha
  severity: high
  description: |
    osTicket installer panel was detected.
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
  tags: misconfig,install,exposure,osticket,vuln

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
# digest: 4a0a00473045022100a44bb31d1f11a70a8f380e9e64b91d79eb072626fc9ecb6c3033b3f35dc5777f022018f39158b53d69f8e378e10707d8f612802cdc5574c7b0521875fb76b7c6aa8d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_osticket-installer-osticket-installer-panel-detect.yaml`](../../pocs/2026/2026_osticket-installer-osticket-installer-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/osticket-installer.yaml
- https://pentest-tools.com/vulnerabilities-exploits/osticket-installer-panel_29434
- http://docs.osticket.com/en/latest/Getting%20Started/Installation.html
- https://forum.osticket.com/d/7913-installation-help-walkthrough
- https://osticket.com/how-to-install-osticket-v1-12-windows-iis/
- https://forum.osticket.com/t/installation-and-setup-help
