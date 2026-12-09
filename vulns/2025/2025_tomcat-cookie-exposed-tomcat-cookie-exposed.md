---
title: 'tomcat-cookie-exposed: Tomcat Cookie Exposed'
cve: ''
severity: 低危
type: ''
vendor: apache
product: Tomcat
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tomcat-cookie-exposed.yaml
biupoc_url: https://poc.biu.life/ti/Ofv0BqwfG3UeBj3Z3zWy7by2AzAudwuG_mgoMA8OvrHcoQm5SuvE4qQHPDyJbu2ZE1H_sXr7zTst
references:
- https://s4e.io/tools/tomcat-cookie-exposed-security-misconfiguration-scanner
- https://www.jvt.me/posts/2020/04/07/tomcat-cookie-disclosure/
- https://tomcat.apache.org/tomcat-9.0-doc/config/cookie-processor.html
- https://stackoverflow.com/questions/57505939/how-to-set-samesite-cookie-in-tomcats-cookie-processor
- https://dev.lucee.org/t/update-to-tomcat-9-0-33-broken-cookies/6854
- https://www.scribd.com/document/750003702/nykaa
- https://tomcat.apache.org/tomcat-10.1-doc/config/cookie-processor.html
---

# tomcat-cookie-exposed: Tomcat Cookie Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ofv0BqwfG3UeBj3Z3zWy7by2AzAudwuG_mgoMA8OvrHcoQm5SuvE4qQHPDyJbu2ZE1H_sXr7zTst) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Tomcat
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Tomcat Cookie is exposed.

## PoC

```yaml
id: tomcat-cookie-exposed

info:
  name: Tomcat Cookie Exposed
  author: tess,dk999
  severity: low
  description: Tomcat Cookie is exposed.
  reference:
    - https://medium.com/bugbountywriteup/apache-example-servlet-leads-to-61a2720cac20
  metadata:
    verified: true
    max-request: 1
  tags: misconfig,apache,tomcat,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/examples/servlets/servlet/CookieExample"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Cookies Example"
          - "Your browser is sending the following cookies:"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d2aa056494b62b609ba1d04b604ba782f4578e0de447a10318141cd4bde9ec19022100d847a48e8fd53664036747aa72b8a2741bc0e01feb88e9b5f55605a23b1a80cf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tomcat-cookie-exposed-tomcat-cookie-exposed.yaml`](../../pocs/2025/2025_tomcat-cookie-exposed-tomcat-cookie-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tomcat-cookie-exposed.yaml
- https://s4e.io/tools/tomcat-cookie-exposed-security-misconfiguration-scanner
- https://www.jvt.me/posts/2020/04/07/tomcat-cookie-disclosure/
- https://tomcat.apache.org/tomcat-9.0-doc/config/cookie-processor.html
- https://stackoverflow.com/questions/57505939/how-to-set-samesite-cookie-in-tomcats-cookie-processor
- https://dev.lucee.org/t/update-to-tomcat-9-0-33-broken-cookies/6854
- https://www.scribd.com/document/750003702/nykaa
- https://tomcat.apache.org/tomcat-10.1-doc/config/cookie-processor.html
