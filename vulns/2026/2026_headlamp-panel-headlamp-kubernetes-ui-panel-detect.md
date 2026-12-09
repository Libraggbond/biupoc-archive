---
title: 'headlamp-panel: Headlamp Kubernetes UI Panel - Detect'
cve: ''
severity: 中危
type: ''
vendor: kubernetes-sigs
product: Headlamp Kubernetes UI
published: '2026-02-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/headlamp-panel.yaml
biupoc_url: https://poc.biu.life/ti/g0C9oWmY0zXQD7ZVhHPFnDvABl92WvudFbV2z0Gk91Gf19dFyuW_yUEQ99UhZF1vTKvZrO_wn7H5zFAtb1DeEU22Yq4
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/headlamp-panel.yaml
- https://headlamp.dev/
- https://github.com/kubernetes-sigs/headlamp
- https://s4e.io/tools/headlamp-kubernetes-ui-panel-detect-1969
- https://kubernetes.io/blog/2026/01/22/headlamp-in-2025-project-highlights/
---

# headlamp-panel: Headlamp Kubernetes UI Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g0C9oWmY0zXQD7ZVhHPFnDvABl92WvudFbV2z0Gk91Gf19dFyuW_yUEQ99UhZF1vTKvZrO_wn7H5zFAtb1DeEU22Yq4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Headlamp Kubernetes UI
- **收录日期**：2026-02-24
- **PoC 状态**：Public

## 描述

Detected Headlamp Kubernetes Web UI panel exposed, which could lead to unauthorized access to Kubernetes cluster management if not properly secured.

## PoC

```yaml
id: headlamp-panel

info:
  name: Headlamp Kubernetes UI Panel - Detect
  author: shamo0
  severity: medium
  description: |
    Detected Headlamp Kubernetes Web UI panel exposed, which could lead to unauthorized access to Kubernetes cluster management if not properly secured.
  reference:
    - https://headlamp.dev/
    - https://github.com/kubernetes-sigs/headlamp
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 2
    product: headlamp
    vendor: kubernetes-sigs
    fofa-query: body="headlampBaseUrl" && body="Headlamp"
  tags: panel,headlamp,kubernetes,exposure

http:
  - method: GET
    path:
      - "{{BaseURL}}/settings/plugins"
      - "{{BaseURL}}/settings/cluster"

    stop-at-first-match: true
    host-redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Headlamp: Kubernetes Web UI", "headlampBaseUrl")'
        condition: and
# digest: 4b0a004830460221009708e3ca820baa4469ce1815cfcdc787cd122b122f20a7558a9f4298be90a959022100c5d7473632883aa8c1c02cf31444f1cf567d968760bf739362ae40dc1d3480fe:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_headlamp-panel-headlamp-kubernetes-ui-panel-detect.yaml`](../../pocs/2026/2026_headlamp-panel-headlamp-kubernetes-ui-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/headlamp-panel.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/headlamp-panel.yaml
- https://headlamp.dev/
- https://github.com/kubernetes-sigs/headlamp
- https://s4e.io/tools/headlamp-kubernetes-ui-panel-detect-1969
- https://kubernetes.io/blog/2026/01/22/headlamp-in-2025-project-highlights/
