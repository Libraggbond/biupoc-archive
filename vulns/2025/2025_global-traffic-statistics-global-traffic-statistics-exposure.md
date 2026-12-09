---
title: 'global-traffic-statistics: Global Traffic Statistics Exposure'
cve: ''
severity: 低危
type: ''
vendor: f5
product: global traffic statistics
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/global-traffic-statistics.yaml
biupoc_url: https://poc.biu.life/ti/YHHboeTbZ07aJ3GYYbWXkTtu3ujDkSyti_WYveHmF2OBnx7wrkYgaedvana8L38x5yhlqYFDXdr7DJL4eXfOg95aU_9TIA
references:
- https://www.scribd.com/document/750003702/nykaa
- https://inrix.com/scorecard/
- https://www.tomtom.com/traffic-index/ranking/
- https://www.hostingadvice.com/how-to/global-data-traffic-stats/
- https://trafficindex.org/
- https://www.statista.com/topics/13797/online-traffic-worldwide/
- https://inrix.com/press-releases/2025-global-traffic-scorecard-us/
- https://www.nature.com/articles/s41597-024-03287-z
- https://www.who.int/teams/social-determinants-of-health/safety-and-mobility/global-status-report-on-road-safety-2023
- https://www.grandviewresearch.com/industry-analysis/network-traffic-analysis-market-report
---

# global-traffic-statistics: Global Traffic Statistics Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YHHboeTbZ07aJ3GYYbWXkTtu3ujDkSyti_WYveHmF2OBnx7wrkYgaedvana8L38x5yhlqYFDXdr7DJL4eXfOg95aU_9TIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：global traffic statistics
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Global Traffic Statistics page is exposed.

## PoC

```yaml
id: global-traffic-statistics

info:
  name: Global Traffic Statistics Exposure
  author: tess
  severity: low
  description: Global Traffic Statistics page is exposed.
  classification:
    cpe: cpe:2.3:a:f5:big-ip_global_traffic_manager:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: f5
    product: big-ip_global_traffic_manager
    shodan-query: title:"Global Traffic Statistics"
  tags: misconfig,global,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Global Traffic Statistics"
          - "Listening on"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022022cc0d4819f018e4dc1633db7304e0112f59a9ef5a6d7f0c27358ddfdb47290202210098e82cb67c517ae5145b5fa4bec5e07939d1fecd76c54b008a789774e6a867c1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_global-traffic-statistics-global-traffic-statistics-exposure.yaml`](../../pocs/2025/2025_global-traffic-statistics-global-traffic-statistics-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/global-traffic-statistics.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://inrix.com/scorecard/
- https://www.tomtom.com/traffic-index/ranking/
- https://www.hostingadvice.com/how-to/global-data-traffic-stats/
- https://trafficindex.org/
- https://www.statista.com/topics/13797/online-traffic-worldwide/
- https://inrix.com/press-releases/2025-global-traffic-scorecard-us/
- https://www.nature.com/articles/s41597-024-03287-z
- https://www.who.int/teams/social-determinants-of-health/safety-and-mobility/global-status-report-on-road-safety-2023
- https://www.grandviewresearch.com/industry-analysis/network-traffic-analysis-market-report
