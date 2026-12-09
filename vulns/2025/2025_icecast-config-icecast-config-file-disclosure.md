---
title: 'icecast-config: Icecast Config - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: icecast-config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/icecast-config.yaml
biupoc_url: https://poc.biu.life/ti/WXukhyKrRxR01Lu6WPl_0QfXHOgheBgWSsqJFKfE75z8tiir-otFhIXfbafnb6ARDTelNqI0U5tHOZn9GIodag
references:
- https://pentest-tools.com/vulnerabilities-exploits/icecast-config-file-disclosure_26923
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- http://icecast.org/docs/icecast-2.4.1/config-file.html
- https://www.icecast.org/docs/icecast-trunk/config_file/
---

# icecast-config: Icecast Config - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WXukhyKrRxR01Lu6WPl_0QfXHOgheBgWSsqJFKfE75z8tiir-otFhIXfbafnb6ARDTelNqI0U5tHOZn9GIodag) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：icecast-config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Icecast Config file is exposed.

## PoC

```yaml
id: icecast-config

info:
  name: Icecast Config - File Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    Icecast Config file is exposed.
  reference:
    - https://icecast.org/docs/icecast-trunk/config_file/
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="icecast.xml"
  tags: exposure,icecast,config,files,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/icecast.xml'

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/xml")'
          - 'contains_all(body, "<hostname>","<fileserve>")'
        condition: and
# digest: 4a0a00473045022100dbb87426dda6ee2d3f06bd2f09a5affba309f38ee05d864c9fa7443b1c8cc740022035f5b3edbc4a9e8705bc273c13e8ad0cfd683496a4c30561a3d30a32e09d36a5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_icecast-config-icecast-config-file-disclosure.yaml`](../../pocs/2025/2025_icecast-config-icecast-config-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/icecast-config.yaml
- https://pentest-tools.com/vulnerabilities-exploits/icecast-config-file-disclosure_26923
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- http://icecast.org/docs/icecast-2.4.1/config-file.html
- https://www.icecast.org/docs/icecast-trunk/config_file/
