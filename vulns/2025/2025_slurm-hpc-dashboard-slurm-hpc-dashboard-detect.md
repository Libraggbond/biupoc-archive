---
title: 'slurm-hpc-dashboard: Slurm HPC Dashboard - Detect'
cve: ''
severity: 中危
type: ''
vendor: schedmd
product: Slurm HPC Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/slurm-hpc-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/AXHCEpxqyBWlh4WxS23_i2oizx3KoGo0y9bK4TNxRE-o1_2NxbNpnvTDChxLaKNvqGMTns6-DVfgy-oTWyuJjQ
references:
- https://github.com/thediymaker/slurm-node-dashboard
- https://www.slurmdash.com/
- https://s4e.io/tools/slurm-hpc-dashboard-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/slurm-hpc-dashboard.yaml
- https://slurm-web.com/
- https://www.hpc.tntech.edu/slurm/
- https://github.com/projectdiscovery/nuclei-templates
- https://slurm.schedmd.com/
---

# slurm-hpc-dashboard: Slurm HPC Dashboard - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AXHCEpxqyBWlh4WxS23_i2oizx3KoGo0y9bK4TNxRE-o1_2NxbNpnvTDChxLaKNvqGMTns6-DVfgy-oTWyuJjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Slurm HPC Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Slurm HPC Dashboard was detected.

## PoC

```yaml
id: slurm-hpc-dashboard

info:
  name: Slurm HPC Dashboard - Detect
  author: ritikchaddha
  severity: medium
  description: |
    Slurm HPC Dashboard was detected.
  reference:
    - https://grafana.com/grafana/dashboards/4323-slurm-dashboard/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:schedmd:slurm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Slurm HPC Dashboard"
    product: slurm
    vendor: schedmd
  tags: misconfig,slurm,dashboard,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/slurm/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Slurm HPC Dashboard</title>'
          - 'content="Slurm HPC dashboard'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a0047304502205ec1199c7278140b1f4b7e782b7ec15c5c8fcf28ed5dc4f4a8ea7db9a7b67367022100ad4ca071091a4a7e4647ce16d55d20f648341cb6f205d872af8c5965e9b96512:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_slurm-hpc-dashboard-slurm-hpc-dashboard-detect.yaml`](../../pocs/2025/2025_slurm-hpc-dashboard-slurm-hpc-dashboard-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/slurm-hpc-dashboard.yaml
- https://github.com/thediymaker/slurm-node-dashboard
- https://www.slurmdash.com/
- https://s4e.io/tools/slurm-hpc-dashboard-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/slurm-hpc-dashboard.yaml
- https://slurm-web.com/
- https://www.hpc.tntech.edu/slurm/
- https://github.com/projectdiscovery/nuclei-templates
- https://slurm.schedmd.com/
