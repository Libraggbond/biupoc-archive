---
title: 'struts-ognl-console: Apache Struts - OGNL Console'
cve: ''
severity: ''
type: ''
vendor: apache
product: Apache Struts
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/struts-ognl-console.yaml
biupoc_url: https://poc.biu.life/ti/yqNWK2AH73j1QlSaQedt2yRJ_VDf3aakjnBaSsAwXgfIIW0ZSVfnQhgwvtE1y_i0If_olGgNPayxyhBWqL58nos
references:
- https://struts.apache.org/core-developers/debugging-interceptor
- https://breakfix.co/posts/apache-struts2-ognl-console-and-devmode-exploitation/
- https://www.akto.io/test/struts-ognl-console-enabled
- https://www.tenable.com/plugins/was/112371
- https://pentest-tools.com/blog/exploiting-ognl-injection-in-apache-struts
- https://struts.apache.org/security/
- https://www.thezdi.com/blog/2020/10/7/cve-2019-0230-apache-struts-ognl-remote-code-execution
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/struts-ognl-console.yaml
---

# struts-ognl-console: Apache Struts - OGNL Console

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yqNWK2AH73j1QlSaQedt2yRJ_VDf3aakjnBaSsAwXgfIIW0ZSVfnQhgwvtE1y_i0If_olGgNPayxyhBWqL58nos) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Apache Struts
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This development console allows the evaluation of OGNL expressions that could lead to Remote Command Execution

## PoC

```yaml
id: struts-ognl-console

info:
  name: Apache Struts - OGNL Console
  author: DhiyaneshDK
  severity: unknown
  description: |
    This development console allows the evaluation of OGNL expressions that could lead to Remote Command Execution
  remediation: Restrict access to the struts console on the production server
  reference:
    - https://github.com/PortSwigger/j2ee-scan/blob/master/src/main/java/burp/j2ee/issues/impl/ApacheStrutsWebConsole.java
  classification:
    cpe: cpe:2.3:a:apache:struts:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: apache
    product: struts
    shodan-query: html:"Struts Problem Report"
  tags: apache,struts,ognl,panel,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/struts/webconsole.html?debug=console'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Welcome to the OGNL console!'

      - type: status
        status:
          - 200
# digest: 490a00463044022015099dde4b0b11dd5aa31a6668d53aedcd0a768c9c8c5a0a254761e5b3b5d024022075246148e0af5bb289b4e9b9293ec26dde9ed438f200a415eb1152fffadb7bf2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_struts-ognl-console-apache-struts-ognl-console.yaml`](../../pocs/2025/2025_struts-ognl-console-apache-struts-ognl-console.yaml)


## 参考链接

- https://struts.apache.org/core-developers/debugging-interceptor
- https://breakfix.co/posts/apache-struts2-ognl-console-and-devmode-exploitation/
- https://www.akto.io/test/struts-ognl-console-enabled
- https://www.tenable.com/plugins/was/112371
- https://pentest-tools.com/blog/exploiting-ognl-injection-in-apache-struts
- https://struts.apache.org/security/
- https://www.thezdi.com/blog/2020/10/7/cve-2019-0230-apache-struts-ognl-remote-code-execution
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/struts-ognl-console.yaml
