---
title: 'oracle-ebs-sqllog-exposure: Oracle EBS SQL Log - Exposure'
cve: ''
severity: 中危
type: ''
vendor: oracle
product: Oracle EBS
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/oracle-ebs-sqllog-exposure.yaml
biupoc_url: https://poc.biu.life/ti/irMzajgjFnteUBZYn0XGadIgPRVtHALosh_nrbIX3ozUX0Me-g9XbyZNSQvU3jcth4pssgUD_e8oEinn_w-wEeXqN042AxSA
references:
- https://pentest-tools.com/vulnerabilities-exploits/oracle-ebs-sql-log-exposure_28502
- https://s4e.io/tools/oracle-ebs-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://cve.imfht.com/poc_detail/c87272e3df1a290d41372297e2a3d08b6a3ccbca
- https://docs.horizon3.ai/knowledge_base/weaknesses/H3-2025-0045/
- https://github.com/projectdiscovery/nuclei-templates/issues/8699
---

# oracle-ebs-sqllog-exposure: Oracle EBS SQL Log - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/irMzajgjFnteUBZYn0XGadIgPRVtHALosh_nrbIX3ozUX0Me-g9XbyZNSQvU3jcth4pssgUD_e8oEinn_w-wEeXqN042AxSA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Oracle EBS
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected exposure of the sqlnet.log file in Oracle E-Business Suite (EBS), which often contained sensitive information such as database connection details, TNS entries, usernames, and error logs.

## PoC

```yaml
id: oracle-ebs-sqllog-exposure

info:
  name: Oracle EBS SQL Log - Exposure
  author: theamanrawat
  severity: medium
  description: |
    Detected exposure of the sqlnet.log file in Oracle E-Business Suite (EBS), which often contained sensitive information such as database connection details, TNS entries, usernames, and error logs.
  reference:
    - https://the-infosec.com/2017/03/29/do-you-know-what-your-erp-is-telling-us/
  metadata:
    verified: false
    max-request: 2
  tags: oracle,ebs,exposure,log,sensitive,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/html/bin/sqlnet.log"
      - "{{BaseURL}}/OA_HTML/bin/sqlnet.log"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "DESCRIPTION="
          - "USER="
        condition: and

      - type: word
        part: header
        words:
          - "text/plain"

      - type: status
        status:
          - 200
# digest: 490a00463044022040dd0ccf64986066bca6fa3c84cca1533b036e19ab70c3b4a6f0ebe6355c0d3202202c3ca9092962c929a22e3b9acc098b053b0dfa19db82fce74eeef957b65572c2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_oracle-ebs-sqllog-exposure-oracle-ebs-sql-log-exposure.yaml`](../../pocs/2026/2026_oracle-ebs-sqllog-exposure-oracle-ebs-sql-log-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/oracle-ebs-sqllog-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/oracle-ebs-sql-log-exposure_28502
- https://s4e.io/tools/oracle-ebs-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://cve.imfht.com/poc_detail/c87272e3df1a290d41372297e2a3d08b6a3ccbca
- https://docs.horizon3.ai/knowledge_base/weaknesses/H3-2025-0045/
- https://github.com/projectdiscovery/nuclei-templates/issues/8699
