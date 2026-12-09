---
title: 'apache-server-status: Apache Server Status Disclosure'
cve: ''
severity: 低危
type: ''
vendor: apache
product: apache-server-status
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-server-status.yaml
biupoc_url: https://poc.biu.life/ti/LnzzU6xLxWqbq79nawY4zT9zmDXJ0oc5Jhlj4wa-pX1UT2SESt9J7mxA-ZUuJIID7oNvwB8nDrVANYXB_n4Jlmf3tA
references:
- https://www.tenable.com/plugins/nessus/10677
- https://noorhomaid.medium.com/apache-http-server-server-status-information-disclosure-770298eb85db
- https://httpd.apache.org/docs/2.4/mod/mod_status.html
- https://support.alertlogic.com/hc/en-us/articles/360004383932-Apache-HTTPd-mod-status-server-status-Information-Disclosure
- https://www.acunetix.com/vulnerabilities/web/apache-server-status-detected/
- https://www.thesmartscanner.com/vulnerability-list/apache-server-status-enabled
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-server-status.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2020-25073
- https://nmap.org/nsedoc/scripts/http-apache-server-status.html
- https://www.ultrared.ai/blog/apache-server-status-a-treasure-trove-for-penetration-testers
- https://s4e.io/tools/apache-server-status-disclosure-scanner
---

# apache-server-status: Apache Server Status Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LnzzU6xLxWqbq79nawY4zT9zmDXJ0oc5Jhlj4wa-pX1UT2SESt9J7mxA-ZUuJIID7oNvwB8nDrVANYXB_n4Jlmf3tA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：apache-server-status
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache /server-status displays information about your Apache status. If you are not using this feature, disable it.

## PoC

```yaml
id: apache-server-status

info:
  name: Apache Server Status Disclosure
  author: thabisocn
  severity: low
  description: |
    Apache /server-status displays information about your Apache status. If you are not using this feature, disable it.
  reference:
    - https://www.exploit-db.com/ghdb/5548
    - https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/apache-server-status-detected/
    - https://www.acunetix.com/vulnerabilities/web/apache-server-status-detected/
  metadata:
    verified: true
    max-request: 2
    google-query:
      - site:*/server-status intext:"Apache server status for"
      - site:*/server-info intext:"Apache server Information"
  tags: misconfig,exposure,apache,debug,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/server-info"
      - "{{BaseURL}}/server-status"

    matchers:
      - type: dsl
        dsl:
          - 'contains_any(body, "Apache Server Status", "Apache Server Information")'
          - 'contains(body, "Server Version")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a00473045022100c987eaf89a9df138224ba5070ae804cf40d0a8616efde2a7245d55106330ca63022064a02d466826790b26e3eea2b57456ba3e703a34b3fe63834a85bbba4c4aed7c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-server-status-apache-server-status-disclosure.yaml`](../../pocs/2025/2025_apache-server-status-apache-server-status-disclosure.yaml)


## 参考链接

- https://www.tenable.com/plugins/nessus/10677
- https://noorhomaid.medium.com/apache-http-server-server-status-information-disclosure-770298eb85db
- https://httpd.apache.org/docs/2.4/mod/mod_status.html
- https://support.alertlogic.com/hc/en-us/articles/360004383932-Apache-HTTPd-mod-status-server-status-Information-Disclosure
- https://www.acunetix.com/vulnerabilities/web/apache-server-status-detected/
- https://www.thesmartscanner.com/vulnerability-list/apache-server-status-enabled
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-server-status.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2020-25073
- https://nmap.org/nsedoc/scripts/http-apache-server-status.html
- https://www.ultrared.ai/blog/apache-server-status-a-treasure-trove-for-penetration-testers
- https://s4e.io/tools/apache-server-status-disclosure-scanner
