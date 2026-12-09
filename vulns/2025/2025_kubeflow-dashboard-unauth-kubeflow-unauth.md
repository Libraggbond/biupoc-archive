---
title: 'kubeflow-dashboard-unauth: Kubeflow Unauth'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Kubeflow
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubeflow-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/lZ2HZRx7IOlmKiuLCXvCoNrsSgC9sPEiBemO6QmV9Vf5h5k67PPv7f5JMSN72ueLJ4gzEBil9P8Z
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubeflow-dashboard-unauth.yaml
- https://github.com/ping-0day/templates/blob/main/kubeflow-dashboard-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.0
- https://www.scribd.com/document/750003702/nykaa
---

# kubeflow-dashboard-unauth: Kubeflow Unauth

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lZ2HZRx7IOlmKiuLCXvCoNrsSgC9sPEiBemO6QmV9Vf5h5k67PPv7f5JMSN72ueLJ4gzEBil9P8Z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Kubeflow
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Kubeflow internal data is exposed.

## PoC

```yaml
id: kubeflow-dashboard-unauth

info:
  name: Kubeflow Unauth
  author: dhiyaneshDk
  severity: high
  description: Kubeflow internal data is exposed.
  reference:
    - https://github.com/kubeflow/kubeflow
  metadata:
    max-request: 1
  tags: kubeflow,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/pipeline/apis/v1beta1/runs?page_size=5&sort_by=created_at%20desc'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '{"runs":[{"id":'
          - 'resource_references'
        condition: and
        part: body

      - type: word
        words:
          - "application/json"
        part: header

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100ce0dc7be709788bae583c88eef7f00356f73be9638531cd55b2b2e9d21b5b97a0220110f49a7949d090c44c0728571c898a85cebaae329dbf747d2f1525f86518563:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kubeflow-dashboard-unauth-kubeflow-unauth.yaml`](../../pocs/2025/2025_kubeflow-dashboard-unauth-kubeflow-unauth.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubeflow-dashboard-unauth.yaml
- https://github.com/ping-0day/templates/blob/main/kubeflow-dashboard-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.0
- https://www.scribd.com/document/750003702/nykaa
