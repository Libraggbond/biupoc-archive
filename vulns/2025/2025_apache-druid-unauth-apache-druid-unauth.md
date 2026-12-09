---
title: 'apache-druid-unauth: Apache Druid Unauth'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Apache Druid Unauth
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache-druid-unauth.yaml
biupoc_url: https://poc.biu.life/ti/NvcnmksIvvprQme26e58dWj8JJ0cnNgJxtktFUsCwudN5yPPAj6x72dXKalbe9YEiXsFSQR8sA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache-druid-unauth.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/apache-druid-unauth.yaml
- https://druid.apache.org/docs/latest/operations/auth/
- https://druid.apache.org/docs/latest/operations/security-overview/
- https://nvd.nist.gov/vuln/detail/CVE-2021-25646
- https://github.com/projectdiscovery/nuclei-templates/commits/main/http/misconfiguration/apache-druid-unauth.yaml
---

# apache-druid-unauth: Apache Druid Unauth

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NvcnmksIvvprQme26e58dWj8JJ0cnNgJxtktFUsCwudN5yPPAj6x72dXKalbe9YEiXsFSQR8sA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Apache Druid Unauth
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

app="Apache Druid"

## PoC

```yaml
id: apache-druid-unauth

info:
  name: Apache Druid Unauth
  author: DhiyaneshDk
  severity: low
  description: Apache Druid is exposed to external users.
  classification:
    cpe: cpe:2.3:a:apache:druid:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: apache
    product: druid
    shodan-query: title:"Apache Druid"
  tags: misconfig,druid,unauth,apache,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/unified-console.html'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Apache Druid</title>'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100a321a7abdf40e3c640506547080fe9a9616f188951a8e12813bd9961d3f16ed60221009041e16d54e946491019c33f60101dbbf5b1a73ffdf73195b3ca3fab0acaa06e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-druid-unauth-apache-druid-unauth.yaml`](../../pocs/2025/2025_apache-druid-unauth-apache-druid-unauth.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache-druid-unauth.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/apache-druid-unauth.yaml
- https://druid.apache.org/docs/latest/operations/auth/
- https://druid.apache.org/docs/latest/operations/security-overview/
- https://nvd.nist.gov/vuln/detail/CVE-2021-25646
- https://github.com/projectdiscovery/nuclei-templates/commits/main/http/misconfiguration/apache-druid-unauth.yaml
