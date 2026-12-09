---
title: 'jdbc-connection-string: JDBC Connection String Disclosure'
cve: ''
severity: ''
type: ''
vendor: ''
product: jdbc-connection-string
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/generic/jdbc-connection-string.yaml
biupoc_url: https://poc.biu.life/ti/yCwMlQgVXFUse6YA16yj9JhmjFRLhGzAQutCs4Rt-vAsQZFWEvXiDlykwEVXqrfCqn-7cUzIvwyPLE-_FqNJHi_SgZxfuA
references:
- https://raw.githubusercontent.com/mazen160/secrets-patterns-db/master/datasets/nuclei-regexes.yml
- https://www.tenable.com/plugins/was/114276
- https://portswigger.net/kb/issues/00600080_database-connection-string-disclosed
- https://softwareengineering.stackexchange.com/questions/389797/jdbc-connection-url-logging-security-risk
- https://vaibhavgaikwad1712.medium.com/unauthorized-access-to-the-database-due-to-exposed-jdbc-url-and-credentials-2fef1b637192
- https://su18.org/post/jdbc-connection-url-attack/
---

# jdbc-connection-string: JDBC Connection String Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yCwMlQgVXFUse6YA16yj9JhmjFRLhGzAQutCs4Rt-vAsQZFWEvXiDlykwEVXqrfCqn-7cUzIvwyPLE-_FqNJHi_SgZxfuA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：jdbc-connection-string
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: jdbc-connection-string

info:
  name: JDBC Connection String Disclosure
  author: Ice3man
  severity: unknown
  metadata:
    max-request: 1
  tags: exposure,token,generic,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    extractors:
      - type: regex
        part: body
        regex:
          - 'jdbc:[a-z:]+://[A-Za-z0-9\.\-_:;=/@?,&]+'
# digest: 4a0a0047304502210080a88bf7189df88254565167a7eff9885f0510a8203b7be3e5d87be5a53ce5d5022041648d6289149f6aa2fc192d998d7abd522e71c309d8079600d6f51bba2d0e4e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jdbc-connection-string-jdbc-connection-string-disclosure.yaml`](../../pocs/2025/2025_jdbc-connection-string-jdbc-connection-string-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/generic/jdbc-connection-string.yaml
- https://raw.githubusercontent.com/mazen160/secrets-patterns-db/master/datasets/nuclei-regexes.yml
- https://www.tenable.com/plugins/was/114276
- https://portswigger.net/kb/issues/00600080_database-connection-string-disclosed
- https://softwareengineering.stackexchange.com/questions/389797/jdbc-connection-url-logging-security-risk
- https://vaibhavgaikwad1712.medium.com/unauthorized-access-to-the-database-due-to-exposed-jdbc-url-and-credentials-2fef1b637192
- https://su18.org/post/jdbc-connection-url-attack/
