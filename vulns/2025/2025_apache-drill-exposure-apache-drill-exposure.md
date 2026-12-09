---
title: 'apache-drill-exposure: Apache Drill Exposure'
cve: ''
severity: 低危
type: ''
vendor: apache
product: Apache Drill
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache-drill-exposure.yaml
biupoc_url: https://poc.biu.life/ti/TsWatZgqCGW-_UFtLC6NHA-63CTaHRoW7IHnnYnDlSFs0j0pMR8giKmJ8N0M_KTk6pG3NiupJqPN
references:
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-B8zS65mA
- https://www.scribd.com/document/750003702/nykaa
- https://vulmon.com/searchpage?q=apache+drill
- https://artifacthub.io/packages/helm/wearefrank/drill/1.2.1
- https://drill.apache.org/
- https://www.cvedetails.com/product/42270/Apache-Drill.html
- https://security.snyk.io/vuln/SNYK-JAVA-ORGAPACHEDRILLCONTRIB-7554679
- https://seclists.org/oss-sec/2024/q3/109
---

# apache-drill-exposure: Apache Drill Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TsWatZgqCGW-_UFtLC6NHA-63CTaHRoW7IHnnYnDlSFs0j0pMR8giKmJ8N0M_KTk6pG3NiupJqPN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Apache Drill
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Drill is exposed.

## PoC

```yaml
id: apache-drill-exposure

info:
  name: Apache Drill Exposure
  author: DhiyaneshDK
  severity: low
  description: Apache Drill is exposed.
  classification:
    cpe: cpe:2.3:a:apache:drill:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: apache
    product: drill
    shodan-query: title:"Apache Drill"
  tags: misconfig,exposure,apache,drill,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Apache Drill</title>'

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022054e51ea5701a6c631cf48250e5732d96e3cca87dc58f028ea1b253bbc0c8942a022100d3e37005beac8a772832ae02069c8d7378d7f9759c78cb0b4ea2b10326292c62:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-drill-exposure-apache-drill-exposure.yaml`](../../pocs/2025/2025_apache-drill-exposure-apache-drill-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache-drill-exposure.yaml
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-B8zS65mA
- https://www.scribd.com/document/750003702/nykaa
- https://vulmon.com/searchpage?q=apache+drill
- https://artifacthub.io/packages/helm/wearefrank/drill/1.2.1
- https://drill.apache.org/
- https://www.cvedetails.com/product/42270/Apache-Drill.html
- https://security.snyk.io/vuln/SNYK-JAVA-ORGAPACHEDRILLCONTRIB-7554679
- https://seclists.org/oss-sec/2024/q3/109
