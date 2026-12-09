---
title: 'apache-jspwiki-ip-userenum: Apache JSPWiki - User IP Enumeration'
cve: ''
severity: 低危
type: ''
vendor: apache
product: Apache JSPWiki
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-jspwiki-ip-userenum.yaml
biupoc_url: https://poc.biu.life/ti/Hck4JyNgD-swZGRVqvkRB7AOejIr-hbTZhXMpvlgj4gg0e6EtFKM1aam3IskwSc6PXmsjnJGtZBteQKcB2i6HXJg0wBA53JCQRMau7cDsQMB
references:
- https://br.linkedin.com/in/%C3%ADcaro-torres-63631945
- https://jspwiki-wiki.apache.org/Wiki.jsp?page=Security
- https://github.com/projectdiscovery/nuclei-templates
- https://jspwiki.apache.org/
- https://github.com/apache/jspwiki
---

# apache-jspwiki-ip-userenum: Apache JSPWiki - User IP Enumeration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hck4JyNgD-swZGRVqvkRB7AOejIr-hbTZhXMpvlgj4gg0e6EtFKM1aam3IskwSc6PXmsjnJGtZBteQKcB2i6HXJg0wBA53JCQRMau7cDsQMB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Apache JSPWiki
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Enumerates the IP Address and users that is currently accessing an Apache JSPWiki web application, leading open source WikiWiki engine, feature-rich and built around standard JEE components (Java, servlets, JSP).

## PoC

```yaml
id: apache-jspwiki-ip-userenum

info:
  name: Apache JSPWiki - User IP Enumeration
  author: icarot
  severity: low
  description: |
    Enumerates the IP Address and users that is currently accessing an Apache JSPWiki web application, leading open source WikiWiki engine, feature-rich and built around standard JEE components (Java, servlets, JSP).
  classification:
    cpe: cpe:2.3:a:apache:jspwiki:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    verified: true
    vendor: apache
    product: jspwiki
  tags: jspwiki,apache,enumeration,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/Wiki.jsp?page=SystemInfo"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<b>Active Wiki Users</b>'
          - 'Number of active sessions'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a341fab1c87f17cf608b19ad60cf15afb13db32c4bdda22b12cd0fe9ce794a54022050244867df8b64d15474b4903950102f52737731fc0f671383b3f28d09d31d7f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-jspwiki-ip-userenum-apache-jspwiki-user-ip-enumeration.yaml`](../../pocs/2025/2025_apache-jspwiki-ip-userenum-apache-jspwiki-user-ip-enumeration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-jspwiki-ip-userenum.yaml
- https://br.linkedin.com/in/%C3%ADcaro-torres-63631945
- https://jspwiki-wiki.apache.org/Wiki.jsp?page=Security
- https://github.com/projectdiscovery/nuclei-templates
- https://jspwiki.apache.org/
- https://github.com/apache/jspwiki
