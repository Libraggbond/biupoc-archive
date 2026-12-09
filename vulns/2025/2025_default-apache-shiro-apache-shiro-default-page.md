---
title: 'default-apache-shiro: Apache Shiro Default Page'
cve: ''
severity: 低危
type: ''
vendor: apache
product: default-apache-shiro
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/default-apache-shiro.yaml
biupoc_url: https://poc.biu.life/ti/HCH9ndB0Ln6R4let70U7Xisdu54aZa7Ruai-Qfo51loJc1aaC-FSOpkKHKP0VgkyRAA3-vLu4r6C1wLFKw
references:
- https://www.scribd.com/document/750003702/nykaa
- https://stackoverflow.com/questions/21569690/apache-shiro-web-application-index-page-as-default-page
- https://shiro.apache.org/
- https://shiro.apache.org/web.html
- https://shiro.apache.org/authentication.html
- https://github.com/apache/shiro
- https://www.baeldung.com/apache-shiro
---

# default-apache-shiro: Apache Shiro Default Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HCH9ndB0Ln6R4let70U7Xisdu54aZa7Ruai-Qfo51loJc1aaC-FSOpkKHKP0VgkyRAA3-vLu4r6C1wLFKw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：default-apache-shiro
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

shodan: title:"Apache Shiro Quickstart"fofa: title="Apache Shiro Quickstart"

## PoC

```yaml
id: default-apache-shiro

info:
  name: Apache Shiro Default Page
  author: DhiyaneshDK
  severity: info
  description: |-
    shodan: title:"Apache Shiro Quickstart"
    fofa: title="Apache Shiro Quickstart"
  tags: tech,apache,shiro
  created: 2023/12/22

rules:
  r0:
    request:
      method: GET
      path: /
    expression: response.status == 200 && response.body.ibcontains(b'<title>Apache Shiro Quickstart</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_default-apache-shiro-apache-shiro-default-page.yaml`](../../pocs/2025/2025_default-apache-shiro-apache-shiro-default-page.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/default-apache-shiro.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://stackoverflow.com/questions/21569690/apache-shiro-web-application-index-page-as-default-page
- https://shiro.apache.org/
- https://shiro.apache.org/web.html
- https://shiro.apache.org/authentication.html
- https://github.com/apache/shiro
- https://www.baeldung.com/apache-shiro
