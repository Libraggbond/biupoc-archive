---
title: 'CNVD-2021-32799: 360 Xintianqing - SQL Injection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: 360 Xintianqing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cnvd/2021/CNVD-2021-32799.yaml
biupoc_url: https://poc.biu.life/ti/EpgyT480b6MH4qfzeTFIihT17u5wfragP4sf1gGf21QM_CLS0Y8xKDbP-Z6JY-C9Ph4HqKjOj6OLiCXPOTI_iXnyLMApl1Tj
references:
- https://pentest-tools.com/vulnerabilities-exploits/360-xintianqing-sql-injection-cnvd-2021-32799_1456
- https://s4e.io/tools/360-xintianqing-sql-injection-cnvd-2021-32799
- https://github.com/zan8in/afrog/blob/main/v2/pocs/afrog-pocs/CNVD/2021/CNVD-2021-32799.yaml
- https://www.cnvd.org.cn/patchInfo/show/270651
- https://blog.51cto.com/u_9691128/4295047
- https://github.com/projectdiscovery/nuclei-templates/pull/8037
- https://github.com/Ashro-one/vuln_report/blob/main/360-xintianqing-ccid-sql-injection.yaml
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
---

# CNVD-2021-32799: 360 Xintianqing - SQL Injection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EpgyT480b6MH4qfzeTFIihT17u5wfragP4sf1gGf21QM_CLS0Y8xKDbP-Z6JY-C9Ph4HqKjOj6OLiCXPOTI_iXnyLMApl1Tj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：360 Xintianqing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Tianqing Terminal Security Management System, designed for government and enterprise use, faces a SQL injection vulnerability. This flaw could enable attackers to access sensitive database information.

## PoC

```yaml
id: CNVD-2021-32799

info:
  name: 360 Xintianqing - SQL Injection
  author: SleepingBag945
  severity: high
  description: |
    The Tianqing Terminal Security Management System, designed for government and enterprise use, faces a SQL injection vulnerability. This flaw could enable attackers to access sensitive database information.
  reference:
    - https://blog.51cto.com/u_9691128/4295047
    - https://www.cnvd.org.cn/patchInfo/show/270651
    - https://github.com/zan8in/afrog/blob/main/v2/pocs/afrog-pocs/CNVD/2021/CNVD-2021-32799.yaml
  metadata:
    verified: true
    max-request: 1
    fofa-query: app="360新天擎"
  tags: cnvd2021,cnvd,360,xintianqing,sqli,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/api/dp/rptsvcsyncpoint?ccid=1'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"reason":'
          - '"success"'
          - '"antiadwa":'
          - '"clientupgrade":'
        condition: and

      - type: word
        part: header
        words:
          - 'application/json'

      - type: status
        status:
          - 200
# digest: 490a004630440220352cd7233936b7f3141b908be0873ec48037c0e56e71f2a391687cef7dba2dde02202f9a3137073a9f1195ebcfbe2755f7c1ee97c3709d3ae0c093c5fa14a29fe4d1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cnvd-2021-32799-360-xintianqing-sql-injection.yaml`](../../pocs/2025/2025_cnvd-2021-32799-360-xintianqing-sql-injection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cnvd/2021/CNVD-2021-32799.yaml
- https://pentest-tools.com/vulnerabilities-exploits/360-xintianqing-sql-injection-cnvd-2021-32799_1456
- https://s4e.io/tools/360-xintianqing-sql-injection-cnvd-2021-32799
- https://github.com/zan8in/afrog/blob/main/v2/pocs/afrog-pocs/CNVD/2021/CNVD-2021-32799.yaml
- https://www.cnvd.org.cn/patchInfo/show/270651
- https://blog.51cto.com/u_9691128/4295047
- https://github.com/projectdiscovery/nuclei-templates/pull/8037
- https://github.com/Ashro-one/vuln_report/blob/main/360-xintianqing-ccid-sql-injection.yaml
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
