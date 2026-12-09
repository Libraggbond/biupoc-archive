---
title: 'mybb-installer: MyBB Installation Panel - Detect'
cve: ''
severity: 高危
type: ''
vendor: mybb
product: MyBB installer
published: '2026-07-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mybb-installer.yaml
biupoc_url: https://poc.biu.life/ti/jMAQq8Y0hHrIJIIBIGj_j_mtwikRNIZ8nRhrMuEIfS2gFG0HU34mcjRS-xARhfoS5ruhBgjelRnCZRDlbb7sLViJtQ
references:
- https://s4e.io/tools/mybb-installation-panel-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/mybb-installation-panel_29433
- https://t3rry1ng.com/blog/nuclei-poc-2026-07-03
- https://docs.mybb.com/1.8/install/
- https://forum.infinityfree.com/t/mybb-installer-fails-with-500-internal-server-error-on-database-step/117262
---

# mybb-installer: MyBB Installation Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jMAQq8Y0hHrIJIIBIGj_j_mtwikRNIZ8nRhrMuEIfS2gFG0HU34mcjRS-xARhfoS5ruhBgjelRnCZRDlbb7sLViJtQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：MyBB installer
- **收录日期**：2026-07-09
- **PoC 状态**：Public

## 描述

Detects exposed MyBB Installation page.

## PoC

```yaml
id: mybb-installer

info:
  name: MyBB Installation Panel - Detect
  author: ritikchaddha
  severity: high
  description: |
    Detects exposed MyBB Installation page.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:L
    cvss-score: 8.6
    cwe-id: CWE-200
    cpe: cpe:2.3:a:mybb:mybb:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: mybb
    product: mybb
    shodan-query:
      - http.title:"MyBB"
      - http.title:"mybb"
    fofa-query: title="mybb"
    google-query: intitle:"mybb"
  tags: misconfig,install,exposure,mybb,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/index.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'MyBB'
          - 'Installation Wizard'
        condition: and

      - type: word
        part: body
        words:
          - 'currently locked'
        negative: true

      - type: status
        status:
          - 200
# digest: 490a0046304402203627a3a3b1c5f9ba1e619ca832e005ec58f607baccbf1df5d440a4bf227370b1022043d4f7bd7e5f3d9841c1bbc707fe2cea4ec5e176b2ed8f1b2f9e4399e47898df:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_mybb-installer-mybb-installation-panel-detect.yaml`](../../pocs/2026/2026_mybb-installer-mybb-installation-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mybb-installer.yaml
- https://s4e.io/tools/mybb-installation-panel-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/mybb-installation-panel_29433
- https://t3rry1ng.com/blog/nuclei-poc-2026-07-03
- https://docs.mybb.com/1.8/install/
- https://forum.infinityfree.com/t/mybb-installer-fails-with-500-internal-server-error-on-database-step/117262
