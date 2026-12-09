---
title: 'confluence-dashboard: Confluence Dashboard Exposed'
cve: ''
severity: 低危
type: ''
vendor: atlassian
product: Confluence Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/confluence-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/Vs91wt5Vc7Vi55-mLOi17hPvQgPnNnQXLbK8KzbFkBllNYsIEdq8IIS52mNLUuLl5inmrLOBBueslZm-
references:
- https://www.scribd.com/document/750003702/nykaa
- https://infosecwriteups.com/hundreds-of-companies-internal-data-exposed-the-confluence-cloud-misconfiguration-63cbc143caea
- https://confluence.atlassian.com/spaces/DOC/pages/169117112/Customizing+the+Confluence+Dashboard
- https://confluence.atlassian.com/spaces/DOC/pages/139374/The+dashboard
- https://cybernews.com/security/atlassian-confluence-server-exposed-instances/
- https://www.midori-global.com/blog/2024/11/08/confluence-dashboards
---

# confluence-dashboard: Confluence Dashboard Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vs91wt5Vc7Vi55-mLOi17hPvQgPnNnQXLbK8KzbFkBllNYsIEdq8IIS52mNLUuLl5inmrLOBBueslZm-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Confluence Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Confluence Dashboard is exposed.

## PoC

```yaml
id: confluence-dashboard

info:
  name: Confluence Dashboard Exposed
  author: tess
  severity: low
  description: Confluence Dashboard is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Dashboard - Confluence"
  tags: misconfig,exposure,confluence,atlassian,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Dashboard - Confluence'
          - 'title="Spaces">'
          - 'Atlassian Confluence'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fe42233bee6cdc149d8dcf764f55fe3a2b074afe7728ea405c842f82ba2200ac02200fd8861c7954bf83f0f6b4a977f0d362e97b9078fde73bb8b0107b368abeb48f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_confluence-dashboard-confluence-dashboard-exposed.yaml`](../../pocs/2025/2025_confluence-dashboard-confluence-dashboard-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/confluence-dashboard.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://infosecwriteups.com/hundreds-of-companies-internal-data-exposed-the-confluence-cloud-misconfiguration-63cbc143caea
- https://confluence.atlassian.com/spaces/DOC/pages/169117112/Customizing+the+Confluence+Dashboard
- https://confluence.atlassian.com/spaces/DOC/pages/139374/The+dashboard
- https://cybernews.com/security/atlassian-confluence-server-exposed-instances/
- https://www.midori-global.com/blog/2024/11/08/confluence-dashboards
