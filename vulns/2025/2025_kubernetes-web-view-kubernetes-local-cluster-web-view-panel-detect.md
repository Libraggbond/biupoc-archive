---
title: 'kubernetes-web-view: Kubernetes Local Cluster Web View Panel- Detect'
cve: ''
severity: 中危
type: ''
vendor: kubernetes
product: kubernetes-web-view
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/kubernetes-web-view.yaml
biupoc_url: https://poc.biu.life/ti/0akGhw0U5qMb3HixBxZJNzdAKdSno6bX8ziRULkrL9YesrKb5hN0BdMl9FQ_u-YLRUHgJvGwYR3MO0y3Uv0o8fEk3L4qWHW7-oB06QmEqqqYNMk
references:
- https://kube-web-view.readthedocs.io/
- https://codeberg.org/hjacobs/kube-web-view/
- https://github.com/hjacobs/kube-web-view
- https://kube-web-view.readthedocs.io/en/latest/setup.html
- https://kube-web-view.readthedocs.io/en/latest/alternatives.html
- https://srcco.de/posts/kubernetes-web-uis-in-2019.html
- https://kubeview.benco.io/
- https://github.com/benc-uk/kubeview
---

# kubernetes-web-view: Kubernetes Local Cluster Web View Panel- Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0akGhw0U5qMb3HixBxZJNzdAKdSno6bX8ziRULkrL9YesrKb5hN0BdMl9FQ_u-YLRUHgJvGwYR3MO0y3Uv0o8fEk3L4qWHW7-oB06QmEqqqYNMk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：kubernetes-web-view
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Kubernetes local cluster web view panel discovered.

## PoC

```yaml
id: kubernetes-web-view

info:
  name: Kubernetes Local Cluster Web View Panel- Detect
  author: tess
  severity: medium
  description: Kubernetes local cluster web view panel discovered.
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N
    cvss-score: 6.5
    cwe-id: CWE-200
    cpe: cpe:2.3:a:kubernetes:kubernetes:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: kubernetes
    product: kubernetes
    shodan-query:
      - title:"Kubernetes Web View"
      - http.title:"kubernetes web view"
    fofa-query:
      - title="kubernetes web view"
      - app="kubernetes-enterprise-manager"
    google-query: intitle:"kubernetes web view"
  tags: panel,misconfig,kubernetes,k8s,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - '{{BaseURL}}/clusters/local'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Kubernetes Web View</title>'
          - 'a href="https://codeberg.org/hjacobs/kube-web-view'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022031024b154c691b30b5794421651874315dc64e50d182d90bb6920432a4b7d03a022100db31913a3b4af2fc0a04c5444ed8f5a3bd53564872b941a003c7dd59d6c18046:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kubernetes-web-view-kubernetes-local-cluster-web-view-panel-detect.yaml`](../../pocs/2025/2025_kubernetes-web-view-kubernetes-local-cluster-web-view-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/kubernetes-web-view.yaml
- https://kube-web-view.readthedocs.io/
- https://codeberg.org/hjacobs/kube-web-view/
- https://github.com/hjacobs/kube-web-view
- https://kube-web-view.readthedocs.io/en/latest/setup.html
- https://kube-web-view.readthedocs.io/en/latest/alternatives.html
- https://srcco.de/posts/kubernetes-web-uis-in-2019.html
- https://kubeview.benco.io/
- https://github.com/benc-uk/kubeview
