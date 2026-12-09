---
title: 'zen-cart-log-exposure: Zen Cart Log File Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Zen Cart
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/zen-cart-log-exposure.yaml
biupoc_url: https://poc.biu.life/ti/W3DQb-qGvpAE8J9vU2jDpbmzY5XD99Kef0QURoj1BMhdaNq-aOMejfrCjJhio_tKWTcF-4R-fGK1gK-7JZ_bcsva
references:
- https://pentest-tools.com/vulnerabilities-exploits/zen-cart-log-file-exposure_28708
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/zen-cart-log-exposure.yaml
- https://cve.imfht.com/poc_detail/2868d5f6570a1e3e5d6c14a69f733835e0889292
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://t3rry1ng.com/blog/nuclei-poc-2026-01-20
- https://docs.zen-cart.com/user/troubleshooting/debug_logs/
- https://www.thatsoftwareguy.com/zencart_logs.html
---

# zen-cart-log-exposure: Zen Cart Log File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W3DQb-qGvpAE8J9vU2jDpbmzY5XD99Kef0QURoj1BMhdaNq-aOMejfrCjJhio_tKWTcF-4R-fGK1gK-7JZ_bcsva) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Zen Cart
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected exposed Zen Cart log files that may contain sensitive information including error messages, file paths, database queries, and customer data.

## PoC

```yaml
id: zen-cart-log-exposure

info:
  name: Zen Cart Log File Exposure
  author: 0x_Akoko
  severity: medium
  description: |
    Detected exposed Zen Cart log files that may contain sensitive information including error messages, file paths, database queries, and customer data.
  reference:
    - https://www.zen-cart.com/
    - https://docs.zen-cart.com/user/troubleshooting/debug_logs/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 5
    shodan-query: http.html:"zen-cart" || http.html:"Zen Cart"
    fofa-query: body="zen-cart" || body="Zen Cart"
  tags: zencart,exposure,logs,ecommerce,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/logs/"
      - "{{BaseURL}}/cache/"
      - "{{BaseURL}}/includes/logs/"
      - "{{BaseURL}}/admin/logs/"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Index of"
          - "myDEBUG"
        condition: and

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        name: log-files
        part: body
        regex:
          - 'myDEBUG[a-zA-Z0-9_-]+\.log'
# digest: 490a0046304402204e1c6da89621b1851aa15b4186cced5688b5931342a35a0c6ea9d3530e379988022066af90082fed80ea5b7f1252f71306e316820fd553a65bf957d2a0ebe0adf119:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_zen-cart-log-exposure-zen-cart-log-file-exposure.yaml`](../../pocs/2026/2026_zen-cart-log-exposure-zen-cart-log-file-exposure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/zen-cart-log-file-exposure_28708
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/zen-cart-log-exposure.yaml
- https://cve.imfht.com/poc_detail/2868d5f6570a1e3e5d6c14a69f733835e0889292
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://t3rry1ng.com/blog/nuclei-poc-2026-01-20
- https://docs.zen-cart.com/user/troubleshooting/debug_logs/
- https://www.thatsoftwareguy.com/zencart_logs.html
