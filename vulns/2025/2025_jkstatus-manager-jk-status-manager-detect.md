---
title: 'jkstatus-manager: JK Status Manager - Detect'
cve: ''
severity: 低危
type: ''
vendor: apache
product: jkstatus manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/jkstatus-manager.yaml
biupoc_url: https://poc.biu.life/ti/bOxiS-Fo2yuoZGBjjwlr5uHs9vBtbU7KRbXxxk4lvfhKjrWOTbQSnP3rD5WPd7LVBj_dtf09hBc62Ihr
references:
- https://www.tenable.com/plugins/was/98398
- https://s4e.io/tools/jk-status-manager-exposure-scanner
- https://tomcat.apache.org/connectors-doc/reference/status.html
- https://beaglesecurity.com/blog/vulnerability/apache-tomcat-jk-status-manager-access.html
- https://github.com/immunIT/CVE-2018-11759
- https://www.acunetix.com/vulnerabilities/web/apache-mod_jk-access-control-bypass/
- https://stackoverflow.com/questions/26125736/how-to-get-tomcat-worker-status-from-jkmanager
- https://istanbul.ebirlik.net/jkstatus
- https://www.middlewarebox.com/2018/09/how-to-monitor-apache-httpd-modjk-status.html
- https://nsfocusglobal.com/apache-mod_jk-access-control-bypass-vulnerability-cve-2018-11759-threat-alert/
---

# jkstatus-manager: JK Status Manager - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bOxiS-Fo2yuoZGBjjwlr5uHs9vBtbU7KRbXxxk4lvfhKjrWOTbQSnP3rD5WPd7LVBj_dtf09hBc62Ihr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：jkstatus manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposed JKStatus manager which is a web-based tool that allows administrators to monitor and manage the connections between the Apache HTTP Server and the Tomcat application server.

## PoC

```yaml
id: jkstatus-manager

info:
  name: JK Status Manager - Detect
  author: pdteam,DhiyaneshDk
  severity: low
  description: |
    Exposed JKStatus manager which is a web-based tool that allows administrators to monitor and manage the connections between the Apache HTTP Server and the Tomcat application server.
  reference:
    - https://github.com/PortSwigger/j2ee-scan/blob/master/src/main/java/burp/j2ee/issues/impl/JKStatus.java
  classification:
    cpe: cpe:2.3:a:apache:tomcat:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 8
    vendor: apache
    product: tomcat
    shodan-query: html:"JK Status Manager"
  tags: config,jk,status,exposure,vuln

http:
  - method: GET

    headers:
      X-Forwarded-For: "127.0.0.1"
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/status"
      - "{{BaseURL}}/jkstatus"
      - "{{BaseURL}}/jkstatus-auth"
      - "{{BaseURL}}/jk-status"
      - "{{BaseURL}}/jkmanager"
      - "{{BaseURL}}/jkmanager-auth"
      - "{{BaseURL}}/jdkstatus"

    stop-at-first-match: true
    matchers:
      - type: word
        words:
          - "JK Status Manager"
# digest: 4a0a004730450220446c0bcb52f7decf946942a4daba74f019160c06416c084f87d945acc26146e20221009035e1744b5f6402cd7703f8aa578ae2ac03c1aeed31136831efc4dcfc98c23e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jkstatus-manager-jk-status-manager-detect.yaml`](../../pocs/2025/2025_jkstatus-manager-jk-status-manager-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/jkstatus-manager.yaml
- https://www.tenable.com/plugins/was/98398
- https://s4e.io/tools/jk-status-manager-exposure-scanner
- https://tomcat.apache.org/connectors-doc/reference/status.html
- https://beaglesecurity.com/blog/vulnerability/apache-tomcat-jk-status-manager-access.html
- https://github.com/immunIT/CVE-2018-11759
- https://www.acunetix.com/vulnerabilities/web/apache-mod_jk-access-control-bypass/
- https://stackoverflow.com/questions/26125736/how-to-get-tomcat-worker-status-from-jkmanager
- https://istanbul.ebirlik.net/jkstatus
- https://www.middlewarebox.com/2018/09/how-to-monitor-apache-httpd-modjk-status.html
- https://nsfocusglobal.com/apache-mod_jk-access-control-bypass-vulnerability-cve-2018-11759-threat-alert/
