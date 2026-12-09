---
title: 'elastic-hd-dashboard: Elastic HD Dashboard Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Elastic HD Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/elastic-hd-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/Ee7QRBq_ib45EfUU5HxcOUAHMcSr2N99WnOjx1IzSw5yyki9Q_IdmmYtocJEIDfCtgEe_-u33hHl0vKtDrEHQA
references:
- https://github.com/qax-os/ElasticHD
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/elastic-hd-dashboard.yaml
- https://github.com/qax-os/ElasticHD/blob/master/index.html
- https://www.scribd.com/document/750003702/nykaa
- https://gitee.com/lzysystem/ElasticHD
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.8
---

# elastic-hd-dashboard: Elastic HD Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ee7QRBq_ib45EfUU5HxcOUAHMcSr2N99WnOjx1IzSw5yyki9Q_IdmmYtocJEIDfCtgEe_-u33hHl0vKtDrEHQA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Elastic HD Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Elastic HD Dashboard is exposed.

## PoC

```yaml
id: elastic-hd-dashboard

info:
  name: Elastic HD Dashboard Exposure
  author: tess
  severity: low
  description: Elastic HD Dashboard is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Elastic HD Dashboard"
  tags: misconfig,exposure,elastic,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Elastic HD Dashboard"
          - "elasticsearch go Edition head plugin"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022056ae5cffc3ee30d7db8fb84f8423472ce9c543938dd39fbc9441bd774c0c48bf022100e6153f0eeae8f1bb2ab81f61d7a0ecf05a5916b72833e6f3978dfed82a0bf49a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_elastic-hd-dashboard-elastic-hd-dashboard-exposure.yaml`](../../pocs/2025/2025_elastic-hd-dashboard-elastic-hd-dashboard-exposure.yaml)


## 参考链接

- https://github.com/qax-os/ElasticHD
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/elastic-hd-dashboard.yaml
- https://github.com/qax-os/ElasticHD/blob/master/index.html
- https://www.scribd.com/document/750003702/nykaa
- https://gitee.com/lzysystem/ElasticHD
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.8
