---
title: 'ntopng-traffic-dashboard: Ntopng Traffic Dashboard - Detect'
cve: ''
severity: 中危
type: ''
vendor: ntop
product: ntopng-traffic-dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ntopng-traffic-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/XUm9TNAdspM5ph5TmjD7Dhe2TZwA1HYbLr_q8eZ2hqOSG6R_xmUSi3H1R_XI2r00kNSebctAOOePbHqoDHChflqaUKYv
references:
- https://www.ntop.org/products/traffic-analysis/ntopng/
- https://github.com/ntop/ntopng
- https://www.ntop.org/guides/ntopng/what_is_ntopng.html
- https://www.ntop.org/
- https://en.wikipedia.org/wiki/Ntopng
- https://lev-0.com/2024/06/21/vyos-for-home-use-part-5-traffic-monitoring-with-ntopng/
- https://www.ntop.org/guides/ntopng/user_interface/network_interface/dashboard/dashboard.html
- https://www.xda-developers.com/ntopng-guide/
- https://www.ntop.org/welcome-to-ntopng-6-0-new-dashboard-vulnerability-scan-cloud-beta-periodic-reports-threshold-based-alerts/
- https://www.ntop.org/introducing-the-new-infrastructure-dashboard-in-ntopng/
---

# ntopng-traffic-dashboard: Ntopng Traffic Dashboard - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XUm9TNAdspM5ph5TmjD7Dhe2TZwA1HYbLr_q8eZ2hqOSG6R_xmUSi3H1R_XI2r00kNSebctAOOePbHqoDHChflqaUKYv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ntopng-traffic-dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ntopng traffic dashboard was detected.

## PoC

```yaml
id: ntopng-traffic-dashboard

info:
  name: Ntopng Traffic Dashboard - Detect
  author: theamanrawat
  severity: medium
  description: Ntopng traffic dashboard was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:ntop:ntopng:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"ntopng - Traffic Dashboard"
    product: ntopng
    vendor: ntop
  tags: misconfig,ntopng,dashboard,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>ntopng - Traffic Dashboard</title>'
          - 'https://github.com/ntop/ntopng'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100a8fe199d404fe4b7f8ccacb319ef9273e516089d757b8e61c344462153862336022100a1ad9a11b23b1aee0f64f0a898462f05be4cf2a729142921304df6ebb28ff08a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ntopng-traffic-dashboard-ntopng-traffic-dashboard-detect.yaml`](../../pocs/2025/2025_ntopng-traffic-dashboard-ntopng-traffic-dashboard-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ntopng-traffic-dashboard.yaml
- https://www.ntop.org/products/traffic-analysis/ntopng/
- https://github.com/ntop/ntopng
- https://www.ntop.org/guides/ntopng/what_is_ntopng.html
- https://www.ntop.org/
- https://en.wikipedia.org/wiki/Ntopng
- https://lev-0.com/2024/06/21/vyos-for-home-use-part-5-traffic-monitoring-with-ntopng/
- https://www.ntop.org/guides/ntopng/user_interface/network_interface/dashboard/dashboard.html
- https://www.xda-developers.com/ntopng-guide/
- https://www.ntop.org/welcome-to-ntopng-6-0-new-dashboard-vulnerability-scan-cloud-beta-periodic-reports-threshold-based-alerts/
- https://www.ntop.org/introducing-the-new-infrastructure-dashboard-in-ntopng/
