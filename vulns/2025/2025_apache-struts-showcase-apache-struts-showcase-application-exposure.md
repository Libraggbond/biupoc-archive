---
title: 'apache-struts-showcase: Apache Struts - ShowCase Application Exposure'
cve: ''
severity: 低危
type: ''
vendor: apache
product: Apache Struts
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache-struts-showcase.yaml
biupoc_url: https://poc.biu.life/ti/i1NZ2ygV-98kNZrhmd209pH4L8l26wtf8N_1ZrIMaO3tfk-YeTOxLmFkaQBTkbrBOaAEZ4D2NvyeoGGEt0kBtTIM72RACgzkuOYD4ucpDpFfxmo
references:
- https://www.criminalip.io/knowledge-hub/blog/17956
- https://www.rapid7.com/db/modules/exploit/multi/http/struts2_code_exec_showcase/
- https://www.tenable.com/plugins/nessus/60096
- https://community.f5.com/kb/technicalarticles/apache-struts-2-showcase-remote-code-execution-cve-2017-9791/283128
- https://www.exploit-db.com/exploits/42324
- https://nvd.nist.gov/vuln/detail/cve-2017-9791
- https://blog.detectify.com/product-updates/vulnerabilities-page-updates/
- https://www.trendmicro.com/en_us/research/17/g/examining-cve-2017-9791-new-apache-struts-remote-code-execution-vulnerability.html
- https://support.alertlogic.com/hc/en-us/articles/115003517706-07-12-17-CVE-2017-9791-Apache-Struts2-Showcase-App-Vulnerability
---

# apache-struts-showcase: Apache Struts - ShowCase Application Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i1NZ2ygV-98kNZrhmd209pH4L8l26wtf8N_1ZrIMaO3tfk-YeTOxLmFkaQBTkbrBOaAEZ4D2NvyeoGGEt0kBtTIM72RACgzkuOYD4ucpDpFfxmo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Apache Struts
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Structs ShowCase Application is exposed.

## PoC

```yaml
id: apache-struts-showcase

info:
  name: Apache Struts - ShowCase Application Exposure
  author: DhiyaneshDK
  severity: low
  description: Apache Structs ShowCase Application is exposed.
  reference:
    - https://github.com/PortSwigger/j2ee-scan/blob/master/src/main/java/burp/j2ee/issues/impl/ApacheStrutsWebConsole.java
  classification:
    cpe: cpe:2.3:a:apache:struts:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: apache
    product: struts
    shodan-query: title:"Struts2 Showcase"
  tags: apache,struts,showcase,misconfig,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - '{{BaseURL}}/struts2-showcase/showcase.action'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Struts2 Showcase'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207adb30449f494de46b7b4109a30339ea7e632f80e39efda5e6c33e8384f86ff3022100931e7371c3638124e1db205773f18282c88caeac07774c5d0a30d7e037274cb6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-struts-showcase-apache-struts-showcase-application-exposure.yaml`](../../pocs/2025/2025_apache-struts-showcase-apache-struts-showcase-application-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache-struts-showcase.yaml
- https://www.criminalip.io/knowledge-hub/blog/17956
- https://www.rapid7.com/db/modules/exploit/multi/http/struts2_code_exec_showcase/
- https://www.tenable.com/plugins/nessus/60096
- https://community.f5.com/kb/technicalarticles/apache-struts-2-showcase-remote-code-execution-cve-2017-9791/283128
- https://www.exploit-db.com/exploits/42324
- https://nvd.nist.gov/vuln/detail/cve-2017-9791
- https://blog.detectify.com/product-updates/vulnerabilities-page-updates/
- https://www.trendmicro.com/en_us/research/17/g/examining-cve-2017-9791-new-apache-struts-remote-code-execution-vulnerability.html
- https://support.alertlogic.com/hc/en-us/articles/115003517706-07-12-17-CVE-2017-9791-Apache-Struts2-Showcase-App-Vulnerability
