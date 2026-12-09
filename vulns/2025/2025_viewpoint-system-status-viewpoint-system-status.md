---
title: 'viewpoint-system-status: ViewPoint System Status'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ViewPoint System Status
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/viewpoint-system-status.yaml
biupoc_url: https://poc.biu.life/ti/PeRhoRME1C1ey9b_CKYawEuJS6g1Ck89q2mzmAhvJc4YRd0KISSA7tGxwGqjGzVw80an1UH3z_r8KGfXQKs
references:
- https://status.viewpoint.com/
- https://help.trimble.com/doc/viewpoint-team/viewpoint-team/administration/view-the-status-of-viewpoint-applications
- https://help.trimble.com/en/viewpoint-team/viewpoint-team/administration/view-the-status-of-viewpoint-applications
- https://support.viewpoint.com/s/
- https://status.viewpoint.com/history
- http://14.200.50.6/
- https://s4e.io/tools/viewpoint-system-status-page-scanner
---

# viewpoint-system-status: ViewPoint System Status

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PeRhoRME1C1ey9b_CKYawEuJS6g1Ck89q2mzmAhvJc4YRd0KISSA7tGxwGqjGzVw80an1UH3z_r8KGfXQKs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ViewPoint System Status
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ViewPoint System status page is exposed.

## PoC

```yaml
id: viewpoint-system-status

info:
  name: ViewPoint System Status
  author: dhiyaneshDK
  severity: low
  description: ViewPoint System status page is exposed.
  metadata:
    max-request: 1
    shodan-query: http.title:"ViewPoint System Status"
  tags: status,exposure,viewpoint,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>ViewPoint System Status</title>'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502201496f0ce5af9a47d6cbfcc70792955c653ff0cb78f809ff3cccc5f639db17d96022100835b23015b7caf5b59bee5344ee61ca896ea536c713249d86948e9a9daf18028:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_viewpoint-system-status-viewpoint-system-status.yaml`](../../pocs/2025/2025_viewpoint-system-status-viewpoint-system-status.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/viewpoint-system-status.yaml
- https://status.viewpoint.com/
- https://help.trimble.com/doc/viewpoint-team/viewpoint-team/administration/view-the-status-of-viewpoint-applications
- https://help.trimble.com/en/viewpoint-team/viewpoint-team/administration/view-the-status-of-viewpoint-applications
- https://support.viewpoint.com/s/
- https://status.viewpoint.com/history
- http://14.200.50.6/
- https://s4e.io/tools/viewpoint-system-status-page-scanner
