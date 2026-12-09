---
title: 'pyramid-debug-toolbar: Pyramid Debug Toolbar'
cve: ''
severity: 中危
type: ''
vendor: ''
product: pyramid debug toolbar
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/pyramid-debug-toolbar.yaml
biupoc_url: https://poc.biu.life/ti/XSdsqKnbSc7X5BcDt5gjF7EgLOioTwehLk4M09btM6g1N_O7HdyKMv9w8ZnxrINlPV1N7q6ZcFG3
references:
- https://github.com/Pylons/pyramid_debugtoolbar
- https://pypi.org/project/pyramid-debugtoolbar/
- https://docs.pylonsproject.org/projects/pyramid_debugtoolbar/en/latest/
- https://docs.pylonsproject.org/projects/pyramid_debugtoolbar/en/latest/api.html
- https://cubicweb.readthedocs.io/en/stable/book/pyramid/debug_toolbar.html
---

# pyramid-debug-toolbar: Pyramid Debug Toolbar

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XSdsqKnbSc7X5BcDt5gjF7EgLOioTwehLk4M09btM6g1N_O7HdyKMv9w8ZnxrINlPV1N7q6ZcFG3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：pyramid debug toolbar
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Pyramid Debug Toolbar provides a debug toolbar useful while you are developing your Pyramid application.

## PoC

```yaml
id: pyramid-debug-toolbar

info:
  name: Pyramid Debug Toolbar
  author: geeknik
  severity: medium
  description: Pyramid Debug Toolbar provides a debug toolbar useful while you are developing your Pyramid application.
  reference:
    - https://github.com/Pylons/pyramid_debugtoolbar
  metadata:
    max-request: 1
  tags: pyramid,logs,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/_debug_toolbar/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>Pyramid Debug Toolbar</title>"
          - "Pyramid DebugToolbar</a>"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f0c5bde3bbca40cc322c7d3d64a4f56f462fed5cc70ff8e81c4de661110aa1e8022033af2a8a46e8ea333e350fe7cbf77df2987c3f0ebbeadb34e5500b025c6022c3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pyramid-debug-toolbar-pyramid-debug-toolbar.yaml`](../../pocs/2025/2025_pyramid-debug-toolbar-pyramid-debug-toolbar.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/pyramid-debug-toolbar.yaml
- https://github.com/Pylons/pyramid_debugtoolbar
- https://pypi.org/project/pyramid-debugtoolbar/
- https://docs.pylonsproject.org/projects/pyramid_debugtoolbar/en/latest/
- https://docs.pylonsproject.org/projects/pyramid_debugtoolbar/en/latest/api.html
- https://cubicweb.readthedocs.io/en/stable/book/pyramid/debug_toolbar.html
