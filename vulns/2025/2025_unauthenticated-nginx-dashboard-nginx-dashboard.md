---
title: 'unauthenticated-nginx-dashboard: Nginx Dashboard'
cve: ''
severity: 低危
type: ''
vendor: nginx
product: Nginx Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-nginx-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/wxPZlngZkmB1WWZk8TJGPNr62CLDQfuMlkwstzzKBC7e1kJWBPNxcjw9xrU8HCmfl6nH4alCv-MGqlvH9OVX
references:
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-nginx-dashboard/
- https://github.com/projectdiscovery/nuclei-templates/issues/4316
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://docs.nginx.com/nginx/admin-guide/monitoring/live-activity-monitoring/
- https://docs.nginx.com/nginx-gateway-fabric/monitoring/dashboard/
---

# unauthenticated-nginx-dashboard: Nginx Dashboard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wxPZlngZkmB1WWZk8TJGPNr62CLDQfuMlkwstzzKBC7e1kJWBPNxcjw9xrU8HCmfl6nH4alCv-MGqlvH9OVX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Nginx Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Nginx Dashboard is exposed.

## PoC

```yaml
id: unauthenticated-nginx-dashboard

info:
  name: Nginx Dashboard
  author: BibekSapkota (sar00n)
  severity: low
  description: Nginx Dashboard is exposed.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-nginx-dashboard/
  metadata:
    max-request: 1
    shodan-query: html:"NGINX+ Dashboard"
  tags: misconfig,nginx,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/dashboard.html"

    max-size: 2048

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Nginx+ Dashboard'

      - type: status
        status:
          - 200
# digest: 4a0a004730450220192dee564883c28804f56050def6ec4161b40ef545797c3114763a195f5b111c022100b88cbf05a8d8a0e4adec33973e9bc60f0b6fa0cfe52a7675dec08bd467dbc56f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthenticated-nginx-dashboard-nginx-dashboard.yaml`](../../pocs/2025/2025_unauthenticated-nginx-dashboard-nginx-dashboard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-nginx-dashboard.yaml
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-nginx-dashboard/
- https://github.com/projectdiscovery/nuclei-templates/issues/4316
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://docs.nginx.com/nginx/admin-guide/monitoring/live-activity-monitoring/
- https://docs.nginx.com/nginx-gateway-fabric/monitoring/dashboard/
