---
title: 'kubernetes-kustomization-disclosure: Kubernetes Kustomize Configuration - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Kubernetes
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/kubernetes-kustomization-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/Strn47wb9IDymEVe86onXGZg_-GvWOtd9RdPEvEFb0hK2slc_YZV7CYGxkFsyNNshExKsBJwZV7ZYX8R5ms-mhO7_rRY3X7IY3W5NZ508eLBAGB_h5cO
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/kubernetes-kustomization-disclosure.yaml
---

# kubernetes-kustomization-disclosure: Kubernetes Kustomize Configuration - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Strn47wb9IDymEVe86onXGZg_-GvWOtd9RdPEvEFb0hK2slc_YZV7CYGxkFsyNNshExKsBJwZV7ZYX8R5ms-mhO7_rRY3X7IY3W5NZ508eLBAGB_h5cO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Kubernetes
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Kubernetes Kustomize configuration was detected.

## PoC

```yaml
id: kubernetes-kustomization-disclosure

info:
  name: Kubernetes Kustomize Configuration - Detect
  author: dhiyaneshDk
  severity: medium
  description: Kubernetes Kustomize configuration was detected.
  reference:
    - https://github.com/detectify/ugly-duckling/blob/master/modules/crowdsourced/kubernetes-kustomization-disclosure.json
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: exposure,config,kubernetes,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/kustomization.yml"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        condition: or
        words:
          - "apiVersion:"
          - "resources:"
          - "namespace:"
          - "commonLabels:"
          - "Kustomization"

      - type: dsl
        dsl:
          - "contains(tolower(header), 'application/yaml')"

      - type: status
        status:
          - 200
# digest: 490a0046304402201fa920539d972b712775ef58b9c15c8e5c598ade0159a1f522717cc8a03776e602206dde06d8fa49c635921bc3ccfa31b9368d1c856e7b44d6e9229a93aa447602cd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kubernetes-kustomization-disclosure-kubernetes-kustomize-configuration-detect.yaml`](../../pocs/2025/2025_kubernetes-kustomization-disclosure-kubernetes-kustomize-configuration-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/kubernetes-kustomization-disclosure.yaml
