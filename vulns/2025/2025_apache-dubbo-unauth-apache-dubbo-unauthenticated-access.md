---
title: 'apache-dubbo-unauth: Apache Dubbo - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Apache Dubbo
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/apache-dubbo-unauth.yaml
biupoc_url: https://poc.biu.life/ti/GdovkALU2X6PXPykbTVcsMw4csrLRt7yqqwrPv4QGsuoL9dcmpqXpVe9pRr-Jim6zjK836LOaKB_CESYdCsC_x1xmOkAv0ilhw
references:
- https://www.youtube.com/watch?v=Hg_ciai_x-s
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/apache-dubbo-unauth.yaml
- https://github.com/apache/dubbo/issues/1073
- https://github.blog/security/vulnerability-research/apache-dubbo-all-roads-lead-to-rce/
- https://nsfocusglobal.com/apache-dubbo-remote-code-execution-vulnerability-cve-2021-43297-notification/
- https://security.snyk.io/vuln/SNYK-JAVA-ORGAPACHEDUBBO-564359
- https://checkmarx.com/blog/apache-dubbo-unauthenticated-remote-code-execution-vulnerability/
- https://dubbo.apache.org/en/overview/notices/
- https://github.com/advisories/GHSA-fprr-rrm8-4534
---

# apache-dubbo-unauth: Apache Dubbo - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GdovkALU2X6PXPykbTVcsMw4csrLRt7yqqwrPv4QGsuoL9dcmpqXpVe9pRr-Jim6zjK836LOaKB_CESYdCsC_x1xmOkAv0ilhw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Apache Dubbo
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Dubbo Unauthenticated Access were detected.

## PoC

```yaml
id: apache-dubbo-unauth

info:
  name: Apache Dubbo - Unauthenticated Access
  author: j4vaovo
  severity: high
  description: |
    Apache Dubbo Unauthenticated Access were detected.
  reference:
    - https://dubbo.apache.org/en/docs3-v2/java-sdk/advanced-features-and-usage/security/auth/
  metadata:
    verified: true
    max-request: 1
    fofa-query: apache dubbo
  tags: network,dubbo,apache,unauth,misconfig,tcp,vuln
tcp:
  - inputs:
      - data: "68656c700d0a"
        type: hex

    host:
      - "{{Hostname}}"
    port: 20880
    read-size: 2048

    matchers:
      - type: word
        words:
          - "trace [service] [method] [times]"
# digest: 4b0a0048304602210087921da6797a43a399fd7d330818e9d2c40f6e65ecce90024190ae19593bdc47022100f27d0320e81fec691c2f3bd7501e4e319fce4ba5a9468b51f9c65bab1998823c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-dubbo-unauth-apache-dubbo-unauthenticated-access.yaml`](../../pocs/2025/2025_apache-dubbo-unauth-apache-dubbo-unauthenticated-access.yaml)


## 参考链接

- https://www.youtube.com/watch?v=Hg_ciai_x-s
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/apache-dubbo-unauth.yaml
- https://github.com/apache/dubbo/issues/1073
- https://github.blog/security/vulnerability-research/apache-dubbo-all-roads-lead-to-rce/
- https://nsfocusglobal.com/apache-dubbo-remote-code-execution-vulnerability-cve-2021-43297-notification/
- https://security.snyk.io/vuln/SNYK-JAVA-ORGAPACHEDUBBO-564359
- https://checkmarx.com/blog/apache-dubbo-unauthenticated-remote-code-execution-vulnerability/
- https://dubbo.apache.org/en/overview/notices/
- https://github.com/advisories/GHSA-fprr-rrm8-4534
