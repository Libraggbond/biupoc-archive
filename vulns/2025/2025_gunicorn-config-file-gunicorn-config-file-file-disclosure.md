---
title: 'gunicorn-config-file: Gunicorn Config File - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gunicorn
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gunicorn-config-file.yaml
biupoc_url: https://poc.biu.life/ti/Wd20_wDai4cIXKJ8_LG8HV4s8qIoRUZHeVqfejqlUPX4jodlw9tuU8EvmCptrbwDnCJ7JF1ed_WA4wK3zVqv1Oq3U1S2Ng
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gunicorn-config-file.yaml
---

# gunicorn-config-file: Gunicorn Config File - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wd20_wDai4cIXKJ8_LG8HV4s8qIoRUZHeVqfejqlUPX4jodlw9tuU8EvmCptrbwDnCJ7JF1ed_WA4wK3zVqv1Oq3U1S2Ng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gunicorn
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Gunicorn Config file is exposed.

## PoC

```yaml
id: gunicorn-config-file

info:
  name: Gunicorn Config File - File Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    Gunicorn Config file is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"gunicorn.conf.py"
  tags: exposure,files,gunicorn,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/gunicorn.conf.py'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'bind ='
          - 'workers ='
        condition: and
        case-insensitive: true

      - type: word
        part: content_type
        words:
          - 'text/x-python'
# digest: 490a0046304402204fc342f2e8a2626dc76575605a673eb23423b85b13eacfe143e9bfc701deb46202207136abd6fa2460c293ab08aec32730fa3b5f39f172baf956d9ef6a47edde531f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gunicorn-config-file-gunicorn-config-file-file-disclosure.yaml`](../../pocs/2025/2025_gunicorn-config-file-gunicorn-config-file-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gunicorn-config-file.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gunicorn-config-file.yaml
