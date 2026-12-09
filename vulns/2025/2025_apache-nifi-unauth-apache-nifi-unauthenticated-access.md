---
title: 'apache-nifi-unauth: Apache NiFi - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Apache NiFi
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-nifi-unauth.yaml
biupoc_url: https://poc.biu.life/ti/MUhGPjgplOhHM9b95UjdEL12DLo1F38Nzja9Hu2tdepo5tLyC1DX2naU4HJC9IQtbSBTY6oU4R2p49Rzfy7NMBeqJrjzb1UnDw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-nifi-unauth.yaml
- https://www.youtube.com/watch?v=2uHJnquZwfI
- https://s4e.io/tools/apache-nifi-unauthenticated-access-scanner
- https://github.com/notnotnotveg/nuclei-custom-templates/blob/main/apache-nifi-unauth.yaml
- https://www.acunetix.com/vulnerabilities/web/unprotected-apache-nifi-api-interface/
---

# apache-nifi-unauth: Apache NiFi - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MUhGPjgplOhHM9b95UjdEL12DLo1F38Nzja9Hu2tdepo5tLyC1DX2naU4HJC9IQtbSBTY6oU4R2p49Rzfy7NMBeqJrjzb1UnDw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Apache NiFi
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache NiFi server was able to be accessed because no authentication was required.

## PoC

```yaml
id: apache-nifi-unauth

info:
  name: Apache NiFi - Unauthenticated Access
  author: pwnhxl
  severity: high
  description: |
    Apache NiFi server was able to be accessed because no authentication was required.
  reference:
    - https://github.com/jm0x0/apache_nifi_processor_rce
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:L
    cvss-score: 8.6
    cwe-id: CWE-285
    cpe: cpe:2.3:a:apache:nifi:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"NiFi"
    fofa-query: title="nifi" && body="Did you mean"
    product: nifi
    vendor: apache
  tags: misconfig,apache,nifi,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/nifi-api/access/config"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"supportsLogin":false}'

      - type: word
        part: header
        words:
          - 'application/json'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f2bb49858db6631f647a271f61509ba87458c48022d4c3d8987dcd7eaf8e59be02201ec2c47badcc86b779200d477546418959f7591fdd57cf1e81a03e90d02c315b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-nifi-unauth-apache-nifi-unauthenticated-access.yaml`](../../pocs/2025/2025_apache-nifi-unauth-apache-nifi-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-nifi-unauth.yaml
- https://www.youtube.com/watch?v=2uHJnquZwfI
- https://s4e.io/tools/apache-nifi-unauthenticated-access-scanner
- https://github.com/notnotnotveg/nuclei-custom-templates/blob/main/apache-nifi-unauth.yaml
- https://www.acunetix.com/vulnerabilities/web/unprotected-apache-nifi-api-interface/
