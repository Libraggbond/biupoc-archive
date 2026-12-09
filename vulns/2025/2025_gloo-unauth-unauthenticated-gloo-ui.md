---
title: 'gloo-unauth: Unauthenticated Gloo UI'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gloounauth
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/gloo-unauth.yaml
biupoc_url: https://poc.biu.life/ti/qZxW_Y-AuMx5i8qmd4HedFASSeQOrcRKJdqcm7byv6bPo-vxIekO8axZiKhwfbrNvGrdDC7x6w
references:
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/gloo-unauth.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates
- https://github.com/shubham-rooter/Nuclei-custom-templates/blob/main/gloo-unauth.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/gloo-unauth.yaml
- https://github.com/aravindb26/CoffinCNt/blob/main/gloo-unauth.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/gloo-unauth.yaml
---

# gloo-unauth: Unauthenticated Gloo UI

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qZxW_Y-AuMx5i8qmd4HedFASSeQOrcRKJdqcm7byv6bPo-vxIekO8axZiKhwfbrNvGrdDC7x6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gloounauth
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Gloo UI is exposed to external users.

## PoC

```yaml
id: gloo-unauth

info:
  name: Unauthenticated Gloo UI
  author: dhiyaneshDk
  severity: high
  description: Gloo UI is exposed to external users.
  metadata:
    max-request: 1
  tags: unauth,gloo,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/fed.rpc.solo.io.GlooInstanceApi/ListClusterDetails'

    headers:
      Content-type: "application/grpc-web+proto"
      Referer: "{{BaseURL}}/admin/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "gke-remote"
        part: body

      - type: word
        words:
          - "application/grpc-web+proto"
        part: header

      - type: status
        status:
          - 200
# digest: 4b0a004830460221009df1ed404d459b129ecef28cdeb175334e306490fb7b9d3d4627454e788efe6d022100d96b3acf846a841856c6c765e9fa0977906615eba351a7ec47b7c1d22286307e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gloo-unauth-unauthenticated-gloo-ui.yaml`](../../pocs/2025/2025_gloo-unauth-unauthenticated-gloo-ui.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/gloo-unauth.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/gloo-unauth.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates
- https://github.com/shubham-rooter/Nuclei-custom-templates/blob/main/gloo-unauth.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/gloo-unauth.yaml
- https://github.com/aravindb26/CoffinCNt/blob/main/gloo-unauth.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/gloo-unauth.yaml
