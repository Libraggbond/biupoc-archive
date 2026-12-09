---
title: 'nifi-unauth: Apache NiFi - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Apache NiFi
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/nifi-unauth.yaml
biupoc_url: https://poc.biu.life/ti/2c-eNM6nRqmZ1aKmMKMSdhtem4EJAaY0Wkxv1loFw5iG_--8QP0UoL78fJVHeOZU1x7HD4--kjO66JJi21plp4u6QzImQQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-nifi-unauth.yaml
- https://s4e.io/tools/apache-nifi-unauthenticated-access-scanner
- https://www.youtube.com/watch?v=2uHJnquZwfI
- https://www.acunetix.com/vulnerabilities/web/unprotected-apache-nifi-api-interface/
- https://www.ksolves.com/blog/big-data/nifi/common-nifi-security-misconfigurations-and-solutions
- https://nifi.apache.org/documentation/security/
---

# nifi-unauth: Apache NiFi - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2c-eNM6nRqmZ1aKmMKMSdhtem4EJAaY0Wkxv1loFw5iG_--8QP0UoL78fJVHeOZU1x7HD4--kjO66JJi21plp4u6QzImQQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Apache NiFi
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache NiFi server was able to be accessed because no authentication was required.shodan: title:"NiFi"fofa: title="nifi" && body="Did you mean"

## PoC

```yaml
id: nifi-unauth

info:
  name: Apache NiFi - Unauthenticated Access
  author: pwnhxl
  severity: high
  verified: true
  description: |-
    Apache NiFi server was able to be accessed because no authentication was required.
    shodan: title:"NiFi"
    fofa: title="nifi" && body="Did you mean"
  reference:
    - https://github.com/jm0x0/apache_nifi_processor_rce
  tags: misconfig,apache,nifi,unauth
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /nifi-api/access/config
    expression: |
      response.status == 200 && 
      response.headers["content-type"].contains("application/json") &&
      response.body.bcontains(b'"supportsLogin":false}')
expression: r0()
```

独立文件：[`pocs/2025/2025_nifi-unauth-apache-nifi-unauthenticated-access.yaml`](../../pocs/2025/2025_nifi-unauth-apache-nifi-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/nifi-unauth.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-nifi-unauth.yaml
- https://s4e.io/tools/apache-nifi-unauthenticated-access-scanner
- https://www.youtube.com/watch?v=2uHJnquZwfI
- https://www.acunetix.com/vulnerabilities/web/unprotected-apache-nifi-api-interface/
- https://www.ksolves.com/blog/big-data/nifi/common-nifi-security-misconfigurations-and-solutions
- https://nifi.apache.org/documentation/security/
