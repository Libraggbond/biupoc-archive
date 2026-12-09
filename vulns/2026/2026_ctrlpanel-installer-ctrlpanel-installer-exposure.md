---
title: 'ctrlpanel-installer: CtrlPanel Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ctrlpanel-installer
published: '2026-07-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ctrlpanel-installer.yaml
biupoc_url: https://poc.biu.life/ti/nDOZdH0NCodEQKHv3_YiXjLlWjIwC_G3iXxZiSqct1a1ad6dYyRRVb-uff55PqpxFL60BDdgtoI75LH79ayP
references:
- https://github.com/Ctrlpanel-gg/panel/security/advisories/GHSA-jmhr-q9q5-fqwh
- https://github.com/Ctrlpanel-gg/panel/releases/tag/1.2.0
- https://cve.circl.lu/vuln/CVE-2026-34234
- https://www.cve.org/CVERecord?id=CVE-2026-34234
- https://github.com/Ctrlpanel-gg/panel
- https://ctrlpanel.gg/docs/getting-started/install
- https://zero-day-monitor.com/en/vulnerabilities/cve-2026-34234
- https://github.com/Ctrlpanel-gg/panel/security
---

# ctrlpanel-installer: CtrlPanel Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nDOZdH0NCodEQKHv3_YiXjLlWjIwC_G3iXxZiSqct1a1ad6dYyRRVb-uff55PqpxFL60BDdgtoI75LH79ayP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ctrlpanel-installer
- **收录日期**：2026-07-09
- **PoC 状态**：Public

## 描述

CtrlPanel is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: ctrlpanel-installer

info:
  name: CtrlPanel Installer Exposure
  author: theamanrawat
  severity: high
  description: CtrlPanel is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"CtrlPanel.gg installer Script"
    fofa-query: body="CtrlPanel | installer"
  tags: misconfig,ctrlpanel,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/installer/'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'CtrlPanel | installer'
          - '<title>CtrlPanel.gg installer Script'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100920ca6fa93237433fffa285aa7dbbcc3bfc1c7cd2de4a9569bd9db585f8bfc9f022100a559e1c525c4220ed8e7380ca7a838063b138443958cf46685073d2f8a2b60a0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_ctrlpanel-installer-ctrlpanel-installer-exposure.yaml`](../../pocs/2026/2026_ctrlpanel-installer-ctrlpanel-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ctrlpanel-installer.yaml
- https://github.com/Ctrlpanel-gg/panel/security/advisories/GHSA-jmhr-q9q5-fqwh
- https://github.com/Ctrlpanel-gg/panel/releases/tag/1.2.0
- https://cve.circl.lu/vuln/CVE-2026-34234
- https://www.cve.org/CVERecord?id=CVE-2026-34234
- https://github.com/Ctrlpanel-gg/panel
- https://ctrlpanel.gg/docs/getting-started/install
- https://zero-day-monitor.com/en/vulnerabilities/cve-2026-34234
- https://github.com/Ctrlpanel-gg/panel/security
