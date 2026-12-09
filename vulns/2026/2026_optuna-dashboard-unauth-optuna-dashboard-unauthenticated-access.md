---
title: 'optuna-dashboard-unauth: Optuna Dashboard - Unauthenticated Access'
cve: ''
severity: 中危
type: ''
vendor: optuna
product: optuna-dashboard
published: '2026-12-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/optuna-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/9sIvS_jVTzh_aJLyrl0dCHOEQ_VCOfzDoqLjVAbAgLOuP48kYFATe_oC91XAYwp0riGpaAGk7cw897TPCCcObP9yVAzs_Gz-CBr55w
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/optuna-dashboard-unauth.yaml
---

# optuna-dashboard-unauth: Optuna Dashboard - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9sIvS_jVTzh_aJLyrl0dCHOEQ_VCOfzDoqLjVAbAgLOuP48kYFATe_oC91XAYwp0riGpaAGk7cw897TPCCcObP9yVAzs_Gz-CBr55w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：optuna-dashboard
- **收录日期**：2026-12-08
- **PoC 状态**：Public

## 描述

Optuna Dashboard, the web dashboard for the Optuna hyperparameter optimization framework, has no built-in authentication. An exposed instance lets anyone list studies, read trial parameters, results and notes, and create, rename or delete studies through its API.

## PoC

```yaml
id: optuna-dashboard-unauth

info:
  name: Optuna Dashboard - Unauthenticated Access
  author: franco944796
  severity: medium
  description: |
    Optuna Dashboard, the web dashboard for the Optuna hyperparameter optimization framework, has no built-in authentication. An exposed instance lets anyone list studies, read trial parameters, results and notes, and create, rename or delete studies through its API.
  remediation: |
    Bind Optuna Dashboard to localhost or place it behind an authenticating reverse proxy, and do not expose it to untrusted networks.
  reference:
    - https://github.com/optuna/optuna-dashboard
    - https://pypi.org/project/optuna-dashboard/
  classification:
    cwe-id: CWE-306
  metadata:
    verified: true
    max-request: 2
    vendor: optuna
    product: optuna-dashboard
  tags: optuna,dashboard,mlops,exposure,misconfig,unauth

http:
  - method: GET
    path:
      - "{{BaseURL}}/dashboard"
      - "{{BaseURL}}/api/studies"

    matchers:
      - type: dsl
        dsl:
          - 'status_code_1 == 200 && contains(body_1, "<title>Optuna Dashboard</title>")'
          - 'status_code_2 == 200 && contains(body_2, "\"study_summaries\":")'
          - 'contains(content_type_2, "application/json")'
        condition: and
# digest: 4b0a00483046022100ad9bb99cfbeba60dc95a6a6280a27c046c1c802fbb1ef557be764c0c934c2605022100a215a96cc0b1029d2fc0ade0c885ca6e1714476a33044f8feb03e8fdba9aa84a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_optuna-dashboard-unauth-optuna-dashboard-unauthenticated-access.yaml`](../../pocs/2026/2026_optuna-dashboard-unauth-optuna-dashboard-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/optuna-dashboard-unauth.yaml
