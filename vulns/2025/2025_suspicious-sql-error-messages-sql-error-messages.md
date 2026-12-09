---
title: 'suspicious-sql-error-messages: SQL - Error Messages'
cve: ''
severity: 高危
type: ''
vendor: ''
product: suspicious sql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/suspicious-sql-error-messages.yaml
biupoc_url: https://poc.biu.life/ti/U_lSYH_tHhZpvqxNlag7j39Sxw_XCPP03DQZY8yRlF0BepA66zrzd7c6iwhDIiYTfbh2bKO19WrSCvMCyGuHgzOgeQ
references:
- https://sigma.nasbench.dev/rules/8a670c6d-7189-4b1c-8017-a417ca84a086
- https://detection.fyi/tags/attack.t1190/
- https://github.com/ControlCompass/ControlCompass.github.io/blob/main/resources/T1190.md
- https://medium.com/@ranjan_15031/democratizing-it-security-with-sigma-fbd0f118d3f7
- https://www.sentinelone.com/vulnerability-database/cve-2020-12271/
- https://brightsec.com/blog/error-based-sql-injection/
- https://www.indusface.com/learning/error-based-sql-injection/
- https://stackoverflow.com/questions/18420239/what-security-risks-are-associated-with-exposing-sql-schema-in-error-messages
- https://pentest-tools.com/blog/sql-injection-attacks
- https://www.sqlinjection.net/errors/
---

# suspicious-sql-error-messages: SQL - Error Messages

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U_lSYH_tHhZpvqxNlag7j39Sxw_XCPP03DQZY8yRlF0BepA66zrzd7c6iwhDIiYTfbh2bKO19WrSCvMCyGuHgzOgeQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：suspicious sql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SQL error messages that indicate probing for an injection attack were detected.

## PoC

```yaml
id: suspicious-sql-error-messages

info:
  name: SQL - Error Messages
  author: geeknik
  severity: critical
  description: SQL error messages that indicate probing for an injection attack were detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H
    cvss-score: 9.8
    cwe-id: CWE-89
  tags: file,logs,sql,error
file:
  - extensions:
      - all

    extractors:
      - type: regex
        name: oracle
        part: body
        regex:
          - 'quoted string not properly terminated'

      - type: regex
        name: mysql
        part: body
        regex:
          - 'You have an error in your SQL syntax'

      - type: regex
        name: sql_server
        part: body
        regex:
          - 'Unclosed quotation mark'

      - type: regex
        name: sqlite
        part: body
        regex:
          - 'near \"\*\"\: syntax error'
          - 'SELECTs to the left and right of UNION do not have the same number of result columns'
# digest: 4a0a00473045022100bfb5ecc073310c8f74cac84d8f9073b3208093b6ac943385ed07b3cae4f02c390220382860a04570ec6396de93c738a871330ba21a26bb772da23ba9fd8551682f4e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_suspicious-sql-error-messages-sql-error-messages.yaml`](../../pocs/2025/2025_suspicious-sql-error-messages-sql-error-messages.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/suspicious-sql-error-messages.yaml
- https://sigma.nasbench.dev/rules/8a670c6d-7189-4b1c-8017-a417ca84a086
- https://detection.fyi/tags/attack.t1190/
- https://github.com/ControlCompass/ControlCompass.github.io/blob/main/resources/T1190.md
- https://medium.com/@ranjan_15031/democratizing-it-security-with-sigma-fbd0f118d3f7
- https://www.sentinelone.com/vulnerability-database/cve-2020-12271/
- https://brightsec.com/blog/error-based-sql-injection/
- https://www.indusface.com/learning/error-based-sql-injection/
- https://stackoverflow.com/questions/18420239/what-security-risks-are-associated-with-exposing-sql-schema-in-error-messages
- https://pentest-tools.com/blog/sql-injection-attacks
- https://www.sqlinjection.net/errors/
