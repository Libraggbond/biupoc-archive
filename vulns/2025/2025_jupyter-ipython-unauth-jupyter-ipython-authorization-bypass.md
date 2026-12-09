---
title: 'jupyter-ipython-unauth: Jupyter ipython - Authorization Bypass'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Jupyter ipython
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jupyter-ipython-unauth.yaml
biupoc_url: https://poc.biu.life/ti/PShC-CDvZB9zr8awHzWzkkTAKn7_kvB65NToCr9tEhw0_GzfRgZenODX8WD1pOvNBNmB84ZpapVYUQ24t5GUP0k7wpWaflJeZg
references:
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/jupyter-ipython-unauth.yaml
- https://github.com/sobinge/nuclei-templates/blob/main/jupyter-ipython-unauth.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/jupyter-ipython-unauth.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/pentest-swissky
---

# jupyter-ipython-unauth: Jupyter ipython - Authorization Bypass

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PShC-CDvZB9zr8awHzWzkkTAKn7_kvB65NToCr9tEhw0_GzfRgZenODX8WD1pOvNBNmB84ZpapVYUQ24t5GUP0k7wpWaflJeZg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Jupyter ipython
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jupyter was able to be accessed without authentication.

## PoC

```yaml
id: jupyter-ipython-unauth

info:
  name: Jupyter ipython - Authorization Bypass
  author: pentest_swissky
  severity: critical
  description: Jupyter was able to be accessed without authentication.
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H
    cvss-score: 10
    cwe-id: CWE-288
  metadata:
    max-request: 1
  tags: unauth,jupyter,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ipython/tree"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        words:
          - ipython/static/components
          - ipython/kernelspecs
        part: body
# digest: 4b0a00483046022100cb88cb01f9d04ce2bedf371989c33d0e869e1faae8cc63ab66dc8b5efbfe1d4002210090426476e6181237f132782722fdb7564521586a9d7797627bfac7049d6700d8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jupyter-ipython-unauth-jupyter-ipython-authorization-bypass.yaml`](../../pocs/2025/2025_jupyter-ipython-unauth-jupyter-ipython-authorization-bypass.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jupyter-ipython-unauth.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/jupyter-ipython-unauth.yaml
- https://github.com/sobinge/nuclei-templates/blob/main/jupyter-ipython-unauth.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/jupyter-ipython-unauth.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/pentest-swissky
