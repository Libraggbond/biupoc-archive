---
title: 'unauth-jupyter-lab: Jupyter Lab - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Jupyter Lab
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jupyter-lab-unauth.yaml
biupoc_url: https://poc.biu.life/ti/bmCf7Vy0KyiYWTI7QFXfi9e7PYtGLZVQeUcXyfv9cZO2fI7QHXpKwQpp8mUpUlZPebhc-VzZrkdrhfefkf2rqpolikdBWfqK
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jupyter-lab-unauth.yaml
---

# unauth-jupyter-lab: Jupyter Lab - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bmCf7Vy0KyiYWTI7QFXfi9e7PYtGLZVQeUcXyfv9cZO2fI7QHXpKwQpp8mUpUlZPebhc-VzZrkdrhfefkf2rqpolikdBWfqK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Jupyter Lab
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

JupyterLab was able to be accessed without authentication.

## PoC

```yaml
id: unauth-jupyter-lab

info:
  name: Jupyter Lab - Unauthenticated Access
  author: j4vaovo
  severity: critical
  description: |
    JupyterLab was able to be accessed without authentication.
  reference:
    - https://paper.seebug.org/2058/
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H
    cvss-score: 10
    cwe-id: CWE-288
  metadata:
    max-request: 1
    shodan-query: http.favicon.hash:450899026
  tags: unauth,jupyter,jupyterlab,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/lab/api/settings/'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"id":'
          - '"settings"'
          - '"schema":'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022030c5a03c7cf26aad63f3e2d0eaeb0c2743de412cff231b908a0b5ad235e4c14c022100f7ff5806efde79281248ad409846581edb2c5484557f79170a65a4e274e7baf3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-jupyter-lab-jupyter-lab-unauthenticated-access.yaml`](../../pocs/2025/2025_unauth-jupyter-lab-jupyter-lab-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jupyter-lab-unauth.yaml
