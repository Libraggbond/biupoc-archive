---
title: 'tomcat-stacktraces: Tomcat Stack Traces Enabled'
cve: ''
severity: 低危
type: ''
vendor: apache
product: tomcatstacktraces
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tomcat-stacktraces.yaml
biupoc_url: https://poc.biu.life/ti/ZoPPT7pgjZh69nV3BS_xXS9O-S-Wp08g9ZIuD3LRTA5fz1DnPqFNBRgAA3puXF-XfcE2MASwVit2XTzlkho
references:
- https://www.acunetix.com/vulnerabilities/web/stack-trace-disclosure-tomcat/
- https://serverfault.com/questions/840211/disable-stacktraces-in-tomcats-error-pages-to-make-it-ready-for-production
- https://github.com/FraunhoferIOSB/FROST-Server/issues/1492
- https://s4e.io/tools/tomcat-stack-traces-enabled-exposure-scanner
- https://www.tenable.com/audits/items/CIS_Apache_Tomcat_7_L1_v1.1.0.audit:39bb6f1c8e25248266d4285bd9b204f6
- https://access.redhat.com/solutions/884243
- https://tomcat.apache.org/tomcat-9.0-doc/config/valve.html
- https://imhoratiu.wordpress.com/2021/08/30/reducing-tomcat-error-page-verbosity/
- https://support.atlassian.com/confluence/kb/hide-details-and-stack-trace-information-in-the-error-pages-of-your-confluence-environment/
- https://tomcat.apache.org/tomcat-9.0-doc/security-howto.html
---

# tomcat-stacktraces: Tomcat Stack Traces Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZoPPT7pgjZh69nV3BS_xXS9O-S-Wp08g9ZIuD3LRTA5fz1DnPqFNBRgAA3puXF-XfcE2MASwVit2XTzlkho) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：tomcatstacktraces
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Examine whether Tomcat stack traces are turned on by employing a designated problematic pattern.

## PoC

```yaml
id: tomcat-stacktraces

info:
  name: Tomcat Stack Traces Enabled
  author: lucky0x0d
  severity: low
  description: |
    Examine whether Tomcat stack traces are turned on by employing a designated problematic pattern.
  classification:
    cpe: cpe:2.3:a:apache:tomcat:*:*:*:*:*:*:*:*
    cwe-id: CWE-209
  metadata:
    verified: true
    max-request: 1
    vendor: apache
    product: tomcat
    shodan-query: title:"Apache Tomcat"
  tags: misconfig,tech,tomcat,apache,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/?f=\['

    matchers:
      - type: dsl
        dsl:
          - 'contains(body, "tomcat")'
          - 'contains(body, "org.apache")'
          - status_code == 400
        condition: and
# digest: 4a0a00473045022100bce994183dbe969350f3d0c275ce415643ac8e26234e822ac3aa0c9c4e5530aa02207e822cd5a90b3c2270881bf6d74cfa5081467cfc092cb123a6297dcefc55feb1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tomcat-stacktraces-tomcat-stack-traces-enabled.yaml`](../../pocs/2025/2025_tomcat-stacktraces-tomcat-stack-traces-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tomcat-stacktraces.yaml
- https://www.acunetix.com/vulnerabilities/web/stack-trace-disclosure-tomcat/
- https://serverfault.com/questions/840211/disable-stacktraces-in-tomcats-error-pages-to-make-it-ready-for-production
- https://github.com/FraunhoferIOSB/FROST-Server/issues/1492
- https://s4e.io/tools/tomcat-stack-traces-enabled-exposure-scanner
- https://www.tenable.com/audits/items/CIS_Apache_Tomcat_7_L1_v1.1.0.audit:39bb6f1c8e25248266d4285bd9b204f6
- https://access.redhat.com/solutions/884243
- https://tomcat.apache.org/tomcat-9.0-doc/config/valve.html
- https://imhoratiu.wordpress.com/2021/08/30/reducing-tomcat-error-page-verbosity/
- https://support.atlassian.com/confluence/kb/hide-details-and-stack-trace-information-in-the-error-pages-of-your-confluence-environment/
- https://tomcat.apache.org/tomcat-9.0-doc/security-howto.html
