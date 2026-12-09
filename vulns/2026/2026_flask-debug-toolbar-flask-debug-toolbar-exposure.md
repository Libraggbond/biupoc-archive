---
title: 'flask-debug-toolbar: Flask Debug Toolbar - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Flask Debug Toolbar
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/debug/flask-debug-toolbar.yaml
biupoc_url: https://poc.biu.life/ti/16VuMYw0se_Y1JE-r898CFv5hUOycabzXmbDuQNda8W0m6Pg7dF97NHwj-V7UfkMhEXF5-UJjNMJ9f4oYZDx-RlG
references:
- https://pentest-tools.com/vulnerabilities-exploits/flask-debug-toolbar-exposure_28657
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/debug/flask-debug-toolbar.yaml
- https://flask-debugtoolbar.readthedocs.io/
- https://pypi.org/project/Flask-DebugToolbar/
- https://github.com/pallets-eco/flask-debugtoolbar
---

# flask-debug-toolbar: Flask Debug Toolbar - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/16VuMYw0se_Y1JE-r898CFv5hUOycabzXmbDuQNda8W0m6Pg7dF97NHwj-V7UfkMhEXF5-UJjNMJ9f4oYZDx-RlG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Flask Debug Toolbar
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected Flask Debug Toolbar was exposed in production, potentially leaking sensitive application information, SQL queries, request data, and configuration details.

## PoC

```yaml
id: flask-debug-toolbar

info:
  name: Flask Debug Toolbar - Exposure
  author: 0x_Akoko
  severity: medium
  description: |
    Detected Flask Debug Toolbar was exposed in production, potentially leaking sensitive application information, SQL queries, request data, and configuration details.
  reference:
    - https://flask-debugtoolbar.readthedocs.io/
    - https://github.com/flask-debugtoolbar/flask-debugtoolbar
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.html:"flDebugToolbar"
    fofa-query: body="flDebugToolbar"
  tags: flask,python,debug,toolbar,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "flDebugToolbar"
          - "flDebugPanelList"
        condition: or

      - type: word
        part: body
        words:
          - "/_debug_toolbar/"
          - "flDebugVersionPanel"
          - "DEBUG_TOOLBAR_STATIC_PATH"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022072787f35c22402cdcaedce088b56fcbf289d4ece18a20bd7a1d8e2e50f06452c022100951f1073e1511ba709723b4e3f8bb479c2002710fd7052ff7ffaba12951a34f3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_flask-debug-toolbar-flask-debug-toolbar-exposure.yaml`](../../pocs/2026/2026_flask-debug-toolbar-flask-debug-toolbar-exposure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/flask-debug-toolbar-exposure_28657
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/debug/flask-debug-toolbar.yaml
- https://flask-debugtoolbar.readthedocs.io/
- https://pypi.org/project/Flask-DebugToolbar/
- https://github.com/pallets-eco/flask-debugtoolbar
