---
title: 'apple-cups-exposure: Apple CUPS Sources - Exposure'
cve: ''
severity: ''
type: ''
vendor: apple
product: Apple CUPS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apple-cups-exposure.yaml
biupoc_url: https://poc.biu.life/ti/IY2uwn03-O2SzmHWFLPQKfp5Cyk72h73IH_dUvJPYhq25HA8QA5VoEX95vDsefNVVe_i8HpqN_lyjaFoyuvNh9nd
references:
- https://github.com/apple/cups
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apple-cups-exposure.yaml
- https://www.cups.org/
- https://openprinting.github.io/cups
- https://en.wikipedia.org/wiki/CUPS
- https://www.evilsocket.net/2024/09/26/Attacking-UNIX-systems-via-CUPS-Part-I/
- https://www.phoronix.com/news/Apple-No-More-CUPS
- https://www.theregister.com/2020/10/15/apple_cups_develoment/
- https://github.com/OpenPrinting/cups
- https://www.bitsight.com/groma-explorer/apple/cups/236
---

# apple-cups-exposure: Apple CUPS Sources - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IY2uwn03-O2SzmHWFLPQKfp5Cyk72h73IH_dUvJPYhq25HA8QA5VoEX95vDsefNVVe_i8HpqN_lyjaFoyuvNh9nd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Apple CUPS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apple CUPS Sources was exposed.

## PoC

```yaml
id: apple-cups-exposure

info:
  name: Apple CUPS Sources - Exposure
  author: DhiyaneshDK
  severity: unknown
  description: |
    Apple CUPS Sources was exposed.
  reference:
    - https://github.com/apple/cups
  classification:
    cpe: cpe:2.3:a:apple:cups:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: apple
    product: cups
    shodan-query: html:"Home - CUPS"
  tags: apple,cups,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - "<title>Home \\- CUPS ([0-9.]+)<\\/title>"

      - type: status
        status:
          - 200
# digest: 490a004630440220072cf9ea5cb2b525f5da0c8ad76d0e3bea59470839b6732f8da4fa7312647f55022037aba7dc561c28669ee68c2d809f09dede9d9d69b103703076c2f011d2906a31:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apple-cups-exposure-apple-cups-sources-exposure.yaml`](../../pocs/2025/2025_apple-cups-exposure-apple-cups-sources-exposure.yaml)


## 参考链接

- https://github.com/apple/cups
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apple-cups-exposure.yaml
- https://www.cups.org/
- https://openprinting.github.io/cups
- https://en.wikipedia.org/wiki/CUPS
- https://www.evilsocket.net/2024/09/26/Attacking-UNIX-systems-via-CUPS-Part-I/
- https://www.phoronix.com/news/Apple-No-More-CUPS
- https://www.theregister.com/2020/10/15/apple_cups_develoment/
- https://github.com/OpenPrinting/cups
- https://www.bitsight.com/groma-explorer/apple/cups/236
