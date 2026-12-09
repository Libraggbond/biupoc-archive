---
title: 'cadvisor-exposure: cAdvisor - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: c Advisor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cadvisor-exposure.yaml
biupoc_url: https://poc.biu.life/ti/OVnOjtUAMkkcrJxigoqx_UvQhzq6to_9T6nwTHBmlBOwjhjdLeAITjmQlpQrxeIRgoQPUVK6WWE
references:
- https://s4e.io/tools/cadvisor-exposure-scanner
- https://medium.com/@anonymousshetty2003/how-i-discovered-a-leaked-cadvisor-panel-dashboard-on-a-website-1f097b526b3e
- https://github.com/google/cadvisor
- https://www.trendmicro.com/vinfo/us/security/news/virtualization-and-cloud/observability-exposed-exploring-risks-in-cloud-native-metrics
- https://prometheus.io/docs/guides/cadvisor/
- https://hackerone.com/reports/1697599
- https://cast.ai/blog/cadvisor/
- https://www.neteye-blog.com/2018/04/how-to-monitor-docker-containers-using-cadvisor-part-1/
- https://www.dash0.com/guides/cadvisor-docker-monitoring
- https://www.trendmicro.com/vinfo/us/security/news/virtualization-and-cloud/leaky-labels-bypassing-traefik-proxy-leveraging-cadvisor-metrics
---

# cadvisor-exposure: cAdvisor - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OVnOjtUAMkkcrJxigoqx_UvQhzq6to_9T6nwTHBmlBOwjhjdLeAITjmQlpQrxeIRgoQPUVK6WWE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：c Advisor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

cAdvisor page was detected.

## PoC

```yaml
id: cadvisor-exposure

info:
  name: cAdvisor - Detect
  author: DhiyaneshDk
  severity: medium
  description: cAdvisor page was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"cAdvisor"
  tags: exposure,misconfig,dashboard,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/containers/'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>cAdvisor - /</title>"

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a004630440220246f74d3be9e69dde02395c31bc76dfdee725817aef991e18da2dce7f73dbbc2022026032582321acadd237a5508c3d8b475933c184fc63cb6a2fda54682a7b31d70:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cadvisor-exposure-cadvisor-detect.yaml`](../../pocs/2025/2025_cadvisor-exposure-cadvisor-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cadvisor-exposure.yaml
- https://s4e.io/tools/cadvisor-exposure-scanner
- https://medium.com/@anonymousshetty2003/how-i-discovered-a-leaked-cadvisor-panel-dashboard-on-a-website-1f097b526b3e
- https://github.com/google/cadvisor
- https://www.trendmicro.com/vinfo/us/security/news/virtualization-and-cloud/observability-exposed-exploring-risks-in-cloud-native-metrics
- https://prometheus.io/docs/guides/cadvisor/
- https://hackerone.com/reports/1697599
- https://cast.ai/blog/cadvisor/
- https://www.neteye-blog.com/2018/04/how-to-monitor-docker-containers-using-cadvisor-part-1/
- https://www.dash0.com/guides/cadvisor-docker-monitoring
- https://www.trendmicro.com/vinfo/us/security/news/virtualization-and-cloud/leaky-labels-bypassing-traefik-proxy-leveraging-cadvisor-metrics
