---
title: 'dont-panic-traceback: DON''T PANIC Traceback'
cve: ''
severity: 低危
type: ''
vendor: ''
product: DON'T PANIC
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dont-panic-traceback.yaml
biupoc_url: https://poc.biu.life/ti/kwffh3mGJ1Mn-Iv4vdIHg1FKfHgvt25EpFQtQ4XbYzG6ycCjaMLXKRu-XSRCuKk-GuIvwkjLggqBX5b1DA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/dont-panic-traceback.yaml
- https://werkzeug.palletsprojects.com/en/stable/debug/
- https://github.com/pallets/werkzeug/blob/main/src/werkzeug/debug/tbtools.py
- https://b33pl0g1c.medium.com/hacking-the-debugging-pin-of-a-flask-application-7364794c4948
- https://github.com/miguelgrinberg/Flask-SocketIO/issues/81
---

# dont-panic-traceback: DON'T PANIC Traceback

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kwffh3mGJ1Mn-Iv4vdIHg1FKfHgvt25EpFQtQ4XbYzG6ycCjaMLXKRu-XSRCuKk-GuIvwkjLggqBX5b1DA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：DON'T PANIC
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

DON'T PANIC Traceback was detected.

## PoC

```yaml
id: dont-panic-traceback

info:
  name: DON'T PANIC Traceback
  author: ritikchaddha
  severity: low
  description: |
    DON'T PANIC Traceback was detected.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Debugger"
  tags: traceback,dont-panic,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: word
        part: body
        words:
          - "most recent call last"
          - "Traceback"
          - "DON'T PANIC"
        condition: and
        case-insensitive: true
# digest: 490a00463044022059f50786061cf71eec8c0d59144b75d4e63d790937c3c8586cca10192b113258022071842d00e6456857d0673f1676c492bd4a1bb2a68dd7d54999848bc06178f352:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dont-panic-traceback-don-t-panic-traceback.yaml`](../../pocs/2025/2025_dont-panic-traceback-don-t-panic-traceback.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dont-panic-traceback.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/dont-panic-traceback.yaml
- https://werkzeug.palletsprojects.com/en/stable/debug/
- https://github.com/pallets/werkzeug/blob/main/src/werkzeug/debug/tbtools.py
- https://b33pl0g1c.medium.com/hacking-the-debugging-pin-of-a-flask-application-7364794c4948
- https://github.com/miguelgrinberg/Flask-SocketIO/issues/81
