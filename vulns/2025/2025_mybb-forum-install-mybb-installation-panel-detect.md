---
title: 'mybb-forum-install: MyBB Installation Panel - Detect'
cve: ''
severity: 高危
type: ''
vendor: mybb
product: mybb forum install
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/mybb/mybb-forum-install.yaml
biupoc_url: https://poc.biu.life/ti/nozuog861DDEnRIEXdcccGkPiJ3hc37kPezGEMrfvvVqRwLBASWtRretB43w4vpvKzI5EfhS7GuHch0MRm4zKZRx4Mh-DjY
references:
- https://s4e.io/tools/mybb-installation-panel-detection-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://docs.mybb.com/1.8/install/
- https://community.mybb.com/thread-64854.html
- https://docs.mybb.com/1.6/Installing/
---

# mybb-forum-install: MyBB Installation Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nozuog861DDEnRIEXdcccGkPiJ3hc37kPezGEMrfvvVqRwLBASWtRretB43w4vpvKzI5EfhS7GuHch0MRm4zKZRx4Mh-DjY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mybb forum install
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MyBB installation panel was detected.

## PoC

```yaml
id: mybb-forum-install

info:
  name: MyBB Installation Panel - Detect
  author: ritikchaddha
  severity: high
  description: MyBB installation panel was detected.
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
  tags: panel,mybb,forum,discovery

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
# digest: 4a0a0047304502207911b7487102096c52bc1882172ffbec8bf89b9859bce30d1923f7f7ab201d9f022100ed01b3603d207d7043adbd0b2184698ad29fc9833ecf96ed87cc116f0df59a9b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mybb-forum-install-mybb-installation-panel-detect.yaml`](../../pocs/2025/2025_mybb-forum-install-mybb-installation-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/mybb/mybb-forum-install.yaml
- https://s4e.io/tools/mybb-installation-panel-detection-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://docs.mybb.com/1.8/install/
- https://community.mybb.com/thread-64854.html
- https://docs.mybb.com/1.6/Installing/
