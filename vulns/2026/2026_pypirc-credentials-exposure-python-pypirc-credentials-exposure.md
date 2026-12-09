---
title: 'pypirc-credentials-exposure: Python .pypirc Credentials - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Python
published: '2026-09-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/pypirc-credentials-exposure.yaml
biupoc_url: https://poc.biu.life/ti/dQGWYmTF2ekEUAL4Js0DLzYnBdX7g6-YSVxqgQ9aMU4OQpLVJ91sjUG9dColKazG6lSKcimNccfhBPwB2ArPNXFQCqOBcZ6uavw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/pypirc-credentials-exposure.yaml
---

# pypirc-credentials-exposure: Python .pypirc Credentials - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dQGWYmTF2ekEUAL4Js0DLzYnBdX7g6-YSVxqgQ9aMU4OQpLVJ91sjUG9dColKazG6lSKcimNccfhBPwB2ArPNXFQCqOBcZ6uavw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Python
- **收录日期**：2026-09-01
- **PoC 状态**：Public

## 描述

Detected A Python .pypirc configuration file is exposed. This file stores the credentials used by tools like twine and setuptools to upload packages to PyPI or a private package index, and it commonly holds a plaintext password or an upload API token.

## PoC

```yaml
id: pypirc-credentials-exposure

info:
  name: Python .pypirc Credentials - Exposure
  author: ChrisJr404
  severity: high
  description: |
    Detected A Python .pypirc configuration file is exposed. This file stores the credentials used by tools like twine and setuptools to upload packages to PyPI or a private package index, and it commonly holds a plaintext password or an upload API token.
  reference:
    - https://packaging.python.org/en/latest/specifications/pypirc/
    - https://twine.readthedocs.io/en/stable/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-522
  metadata:
    verified: false
    max-request: 2
    google-query: intitle:"index of" ".pypirc"
  tags: exposure,config,pypi,python,credentials,files

http:
  - raw:
      - |
        GET /.pypirc HTTP/1.1
        Host: {{Hostname}}
      - |
        GET /.config/.pypirc HTTP/1.1
        Host: {{Hostname}}
      - |
        GET /.pypirc.bak HTTP/1.1
        Host: {{Hostname}}

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "[distutils]"
          - "[pypi]"
          - "[testpypi]"
        condition: or

      - type: word
        part: body
        words:
          - "password"
          - "username"
        condition: or

      - type: word
        part: body
        words:
          - "MongoDB over HTTP on the native"
          - "application/javascript"
          - "application/x-javascript"
          - "application/json"
          - "application/xml"
          - "text/xml"
          - "<html"
          - "<!doctype"
          - "<script"
          - "<meta"
          - "image/"
          - "Response xmlns"
        condition: or
        negative: true
# digest: 4b0a00483046022100f0e3f7f7faac586d31f97dd5c3d1e11c1e373cfa46a7baa771f455c5a9d914ad022100f2c23442a16d2132582cee0c9b930a9bde0ed18317eab582ca988d1580aeef27:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_pypirc-credentials-exposure-python-pypirc-credentials-exposure.yaml`](../../pocs/2026/2026_pypirc-credentials-exposure-python-pypirc-credentials-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/pypirc-credentials-exposure.yaml
