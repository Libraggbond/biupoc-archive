---
title: 'dell-laser-printer-unauth: Dell Laser Printer - Unauthenticated Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Dell Laser Printer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/dell-laser-printer-unauth.yaml
biupoc_url: https://poc.biu.life/ti/9m5_OuCUeRt2DM2cK3f4BmSkeC8g2QAdy8IoeNkKz9WZHyFu-B8r4rtODqpQFXnW4n9y7dE74wWqw5H5Ccynbx8eaWXExnZwPs_LHiSYZFmM
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/iot/dell-laser-printer-unauth.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/dell-laser-printer-unauth.yaml
- https://cve.imfht.com/poc_detail/d2c1020cb32dd413096b41062d0069f388ad4237
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
---

# dell-laser-printer-unauth: Dell Laser Printer - Unauthenticated Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9m5_OuCUeRt2DM2cK3f4BmSkeC8g2QAdy8IoeNkKz9WZHyFu-B8r4rtODqpQFXnW4n9y7dE74wWqw5H5Ccynbx8eaWXExnZwPs_LHiSYZFmM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Dell Laser Printer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Dell Laser Printer web interface was accessible without authentication.

## PoC

```yaml
id: dell-laser-printer-unauth

info:
  name: Dell Laser Printer - Unauthenticated Detect
  author: pussycat0x
  severity: high
  description: |
    The Dell Laser Printer web interface was accessible without authentication.
  metadata:
    max-request: 1
    shodan-query: title="Laser Printer"
    verified: true
  tags: dell,iot,unauth,misconfig,printer,intrusive,vuln,discovery

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains_all(body, '<TITLE>Dell','Laser Printer</TITLE>')"
        condition: and

    extractors:
      - type: regex
        part: body
        name: printer_version
        regex:
          - 'Dell([ 0-9A-Za-z]+).*Laser Printer'

  - method: GET
    path:
      - "{{BaseURL}}/cgi-bin/dynamic/config/secure/security.html"

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains_all(body, 'Security','Security')"
        condition: and
        internal: true
# digest: 4b0a00483046022100d91f58f0d9fc8f04eac145caf29ff6c8563637872846aa085887fae1de56e1f5022100e8e6b952f4c46410605a86660d9d55d5297d3a1ed4d359b2efc7440ade744bce:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dell-laser-printer-unauth-dell-laser-printer-unauthenticated-detect.yaml`](../../pocs/2025/2025_dell-laser-printer-unauth-dell-laser-printer-unauthenticated-detect.yaml)


## 参考链接

- https://github.com/runZeroInc/nuclei-templates/blob/main/http/iot/dell-laser-printer-unauth.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/dell-laser-printer-unauth.yaml
- https://cve.imfht.com/poc_detail/d2c1020cb32dd413096b41062d0069f388ad4237
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
