---
title: 'helm-dashboard-exposure: Helm Dashboard - Exposure'
cve: ''
severity: 中危
type: ''
vendor: helm
product: Helm Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/helm-dashboard-exposure.yaml
biupoc_url: https://poc.biu.life/ti/2-hOAEtsvCRUtxeocNyS6cih2Rab1gGKhkhkfW4Q_sjaqsiNFzFZ6DbrkEW0F2edF2WgG5C8eZ6Qqamjxw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/helm-dashboard-exposure.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/152181209
- https://github.com/traefik/traefik-helm-chart/issues/186
- https://komodor.com/learn/helm-dashboard-8-must-have-features-and-how-to-get-started/
- https://artifacthub.io/packages/helm/komodor/helm-dashboard
- https://oneuptime.com/blog/post/2026-01-17-helm-dashboard-visual-management/view
- https://www.techradar.com/pro/security/kubernetes-helm-charts-can-expose-data-without-users-ever-knowing
---

# helm-dashboard-exposure: Helm Dashboard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2-hOAEtsvCRUtxeocNyS6cih2Rab1gGKhkhkfW4Q_sjaqsiNFzFZ6DbrkEW0F2edF2WgG5C8eZ6Qqamjxw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Helm Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: helm-dashboard-exposure

info:
  name: Helm Dashboard - Exposure
  author: DhiyaneshDk
  severity: medium
  classification:
    cpe: cpe:2.3:a:helm:helm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: helm
    product: helm
    shodan-query: http.favicon.hash:-594722214
  tags: helm,exposure,dashboard,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Helm Dashboard</title>"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e4022a769c787704b4deb66b19939acdf862ccb35af03998ec057c76bb46536702200552fae72fd82c03a01c2e9c2334c345aea19cdaedc689710dd6b485ed606591:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_helm-dashboard-exposure-helm-dashboard-exposure.yaml`](../../pocs/2025/2025_helm-dashboard-exposure-helm-dashboard-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/helm-dashboard-exposure.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/152181209
- https://github.com/traefik/traefik-helm-chart/issues/186
- https://komodor.com/learn/helm-dashboard-8-must-have-features-and-how-to-get-started/
- https://artifacthub.io/packages/helm/komodor/helm-dashboard
- https://oneuptime.com/blog/post/2026-01-17-helm-dashboard-visual-management/view
- https://www.techradar.com/pro/security/kubernetes-helm-charts-can-expose-data-without-users-ever-knowing
