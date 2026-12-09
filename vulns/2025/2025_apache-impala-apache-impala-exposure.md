---
title: 'apache-impala: Apache Impala - Exposure'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Impala
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache-impala.yaml
biupoc_url: https://poc.biu.life/ti/QtoNz_ox0KznmnRUlpTdk0YiH7qCnO7e6PxvnopjaXBSUSyOF8Kjzh1TyLBvjLaO8f24AV6XQaI
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://impala.apache.org/
- https://en.wikipedia.org/wiki/Apache_Impala
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/apache-impala.yaml
---

# apache-impala: Apache Impala - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QtoNz_ox0KznmnRUlpTdk0YiH7qCnO7e6PxvnopjaXBSUSyOF8Kjzh1TyLBvjLaO8f24AV6XQaI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Impala
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Impala is exposed.

## PoC

```yaml
id: apache-impala

info:
  name: Apache Impala - Exposure
  author: DhiyaneshDk
  severity: medium
  description: Apache Impala is exposed.
  reference:
    - https://www.facebook.com/photo/?fbid=627585602745296&set=pcb.627585619411961
  classification:
    cpe: cpe:2.3:a:apache:impala:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: apache
    product: impala
    shodan-query: http.favicon.hash:587330928
  tags: misconfig,apache,impala,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Apache Impala'
          - 'Process Info'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022015aedf70dc93b90fd4251fcda04c396fce8ce4f85e20f83aced30ba3115ec756022008cd03ec432449bf8398e28b694a45dc95273d17c0c6093f00b3a37a3a7d2a16:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-impala-apache-impala-exposure.yaml`](../../pocs/2025/2025_apache-impala-apache-impala-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache-impala.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://impala.apache.org/
- https://en.wikipedia.org/wiki/Apache_Impala
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/apache-impala.yaml
