---
title: 'phpnow-works: PHPnow works - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: phpnow-works
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpnow-works.yaml
biupoc_url: https://poc.biu.life/ti/5HHO2-44AERQcclJv6GSjrPrbM6K38vLWIUCDwB7v-u_n9y7sdHe2VHH-DH4UxwOcRwzs1Zr_V4
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/issues/8657
- https://reversethatapp.github.io/disclosures/phpinfo-exposure-eproject-ednovation-subdomain/
- https://medium.com/@anshubind89/%EF%B8%8F-the-day-i-found-a-phpinfo-page-exposed-in-production-and-why-it-was-worth-more-than-200-1e6c902e1f4a
- https://security.stackexchange.com/questions/56514/php-files-browsable-is-this-a-vulnerability
- https://stackoverflow.com/questions/3196011/what-security-problems-could-come-from-exposing-phpinfo-to-end-users
---

# phpnow-works: PHPnow works - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5HHO2-44AERQcclJv6GSjrPrbM6K38vLWIUCDwB7v-u_n9y7sdHe2VHH-DH4UxwOcRwzs1Zr_V4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：phpnow-works
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PHPnow works is exposed.

## PoC

```yaml
id: phpnow-works

info:
  name: PHPnow works - Exposure
  author: DhiyaneshDk
  severity: low
  description: PHPnow works is exposed.
  reference:
    - https://www.facebook.com/photo/?fbid=618545156982674&set=a.467014098802448
  metadata:
    verified: true
    max-request: 1
    shodan-query: "PHPnow works"
  tags: misconfig,phpnow,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>PHPnow Works!</title>'
          - 'Server Information'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d275b0f1880c88fbe34486076c011256a481b0a7d8840c1153d33e25b9b36c0f022100ae37f3b12e00023e12d2f3cd26ee549baab0807bfe29e87cf83dd3a8109c632d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phpnow-works-phpnow-works-exposure.yaml`](../../pocs/2025/2025_phpnow-works-phpnow-works-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpnow-works.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/issues/8657
- https://reversethatapp.github.io/disclosures/phpinfo-exposure-eproject-ednovation-subdomain/
- https://medium.com/@anshubind89/%EF%B8%8F-the-day-i-found-a-phpinfo-page-exposed-in-production-and-why-it-was-worth-more-than-200-1e6c902e1f4a
- https://security.stackexchange.com/questions/56514/php-files-browsable-is-this-a-vulnerability
- https://stackoverflow.com/questions/3196011/what-security-problems-could-come-from-exposing-phpinfo-to-end-users
