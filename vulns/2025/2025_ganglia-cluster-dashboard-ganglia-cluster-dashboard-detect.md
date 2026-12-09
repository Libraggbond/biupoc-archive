---
title: 'ganglia-cluster-dashboard: Ganglia Cluster Dashboard - Detect'
cve: ''
severity: 低危
type: ''
vendor: ganglia
product: Ganglia Cluster Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ganglia-cluster-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/ZVrZCPgQw8ubuEZSS5KjH4O3RgImRLFFlhIp_jSONEljaQPcenUOImx62NKkgNsklPEqimkEysRjKpZU6ROj-VYvsqphpQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/ganglia-cluster-dashboard_25633
- https://s4e.io/tools/ganglia-cluster-dashboard-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ganglia-cluster-dashboard.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=1e8c88369ab92667d64d013861ef2d9cfc269d6c+34
- https://ganglia.github.io/
---

# ganglia-cluster-dashboard: Ganglia Cluster Dashboard - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZVrZCPgQw8ubuEZSS5KjH4O3RgImRLFFlhIp_jSONEljaQPcenUOImx62NKkgNsklPEqimkEysRjKpZU6ROj-VYvsqphpQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Ganglia Cluster Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ganglia Cluster dashboard was detected.

## PoC

```yaml
id: ganglia-cluster-dashboard

info:
  name: Ganglia Cluster Dashboard - Detect
  author: ritikchaddha
  severity: low
  description: |
    Ganglia Cluster dashboard was detected.
  classification:
    cpe: cpe:2.3:a:ganglia:ganglia-web:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: ganglia
    product: ganglia-web
    shodan-query: html:"ganglia_form.submit()"
  tags: misconfig,ganglia,dashboard,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/ganglia/"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'ganglia_form.submit()'

      - type: status
        status:
          - 200
# digest: 490a0046304402201546e6c1f3ac7b3e1f86041b7964f8d30597f46754c70a5cfcc8d1518efe1eb3022029d6a6062aaabdc5d2c99b31cf7496b8e0b268457f3081d921aa9198fe56a604:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ganglia-cluster-dashboard-ganglia-cluster-dashboard-detect.yaml`](../../pocs/2025/2025_ganglia-cluster-dashboard-ganglia-cluster-dashboard-detect.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/ganglia-cluster-dashboard_25633
- https://s4e.io/tools/ganglia-cluster-dashboard-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ganglia-cluster-dashboard.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=1e8c88369ab92667d64d013861ef2d9cfc269d6c+34
- https://ganglia.github.io/
