---
title: 'searchreplacedb2-exposure: Safe Search Replace Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: searchreplacedb2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/searchreplacedb2-exposure.yaml
biupoc_url: https://poc.biu.life/ti/fNTd3lzML99s1U8rWkbaXtgwL60q7PF98Z5jpVLw67vfQHxDIhh__uUc7r-SkAwjmkyI1vKbyzFw4KkRLFMDXKOc
references:
- https://www.wordfence.com/blog/2017/07/searchreplacedb2-security/
- https://s4e.io/tools/safe-search-replace-exposure-scanner
- https://mygit.osfipin.com/release/128888642
- https://interconnectit.com/search-and-replace-for-wordpress-databases/
- https://gist.github.com/5871976
- https://wordpress.org/support/plugin/safe-search-replace/
---

# searchreplacedb2-exposure: Safe Search Replace Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fNTd3lzML99s1U8rWkbaXtgwL60q7PF98Z5jpVLw67vfQHxDIhh__uUc7r-SkAwjmkyI1vKbyzFw4KkRLFMDXKOc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：searchreplacedb2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Safe Search Replace is exposed leaking internal info.

## PoC

```yaml
id: searchreplacedb2-exposure

info:
  name: Safe Search Replace Exposure
  author: kazet
  severity: high
  description: Safe Search Replace is exposed leaking internal info.
  reference:
    - https://interconnectit.com/search-and-replace-for-wordpress-databases/
    - https://github.com/interconnectit/Search-Replace-DB
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"searchreplacedb2.php"
    fofa-query: body="searchreplacedb2.php"
  tags: misconfig,searchreplacedb2,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/searchreplacedb2.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Database details"
          - "Safe Search Replace"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b86c939931fedb3502245929f42267f90508ef62878167bd8108cd8aaef346c2022100939d5fd36dc0e7ccbc9f3a092f6acdeeb4c97bd822f462776097e8ccf2a9bf6a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_searchreplacedb2-exposure-safe-search-replace-exposure.yaml`](../../pocs/2025/2025_searchreplacedb2-exposure-safe-search-replace-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/searchreplacedb2-exposure.yaml
- https://www.wordfence.com/blog/2017/07/searchreplacedb2-security/
- https://s4e.io/tools/safe-search-replace-exposure-scanner
- https://mygit.osfipin.com/release/128888642
- https://interconnectit.com/search-and-replace-for-wordpress-databases/
- https://gist.github.com/5871976
- https://wordpress.org/support/plugin/safe-search-replace/
