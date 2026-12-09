---
title: 'mobiproxy-dashboard: MobiProxy Dashboard - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: mobiproxy dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mobiproxy-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/0dqXPHsJ9sZx49O_pmqnhiz2wQx56cKFFD6lHKxOn2cyXN3jdIp9kZKnFobI8zA43wmyF9UddYlzcmSaNqw_
references:
- https://s4e.io/tools/mobiproxy-dashboard-configuration-disclosure-scanner
- https://mobiproxy.store/auth/
- https://mobiproxy.store/
- https://mobiproxy-free-vpn-proxy.en.uptodown.com/android
- https://www.scribd.com/document/750003702/nykaa
- https://mobiproxy.en.download.it/android
---

# mobiproxy-dashboard: MobiProxy Dashboard - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0dqXPHsJ9sZx49O_pmqnhiz2wQx56cKFFD6lHKxOn2cyXN3jdIp9kZKnFobI8zA43wmyF9UddYlzcmSaNqw_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：mobiproxy dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MobiProxy dashboard was detected.

## PoC

```yaml
id: mobiproxy-dashboard

info:
  name: MobiProxy Dashboard - Detect
  author: tess
  severity: medium
  description: MobiProxy dashboard was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"MobiProxy"
  tags: dashboard,exposure,mobiproxy,misconfig,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>MobiProxy'
          - 'Dashboard'
          - 'Setting'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100df68db0a6caaa1ef305b145758c382f5249ff7c79f5e8aa2148697ff4fc23f4102205bcb0637769638b6a4c74719cd0825ed9adf55ba088c9c79636722d076319fd3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mobiproxy-dashboard-mobiproxy-dashboard-detect.yaml`](../../pocs/2025/2025_mobiproxy-dashboard-mobiproxy-dashboard-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mobiproxy-dashboard.yaml
- https://s4e.io/tools/mobiproxy-dashboard-configuration-disclosure-scanner
- https://mobiproxy.store/auth/
- https://mobiproxy.store/
- https://mobiproxy-free-vpn-proxy.en.uptodown.com/android
- https://www.scribd.com/document/750003702/nykaa
- https://mobiproxy.en.download.it/android
