---
title: 'Swagger-UI-XSS: 3.14.1<=Swagger-UI-XSS< 3.38.0'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Swagger-UI-XSS
published: '2025-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fcQnbEv-GFoDIcVQ9QJB_v-U-3kaLKyj07mhiVke44nNjTr0DYZl7tbYu44DfhwQGe4NONFoCOqtZA
references:
- https://github.com/VictorNS69/swagger-ui-xss
- https://www.tenable.com/plugins/was/113267
- https://blog.vidocsecurity.com/blog/hacking-swagger-ui-from-xss-to-account-takeovers
- https://github.com/gilsgil/swagger-xss
- https://www.acunetix.com/vulnerabilities/web/swagger-ui-dom-xss-vulnerability/
- https://the-red.team/post/templates/swagger-xss/
- https://docs.ed-fi.org/reference/roadmap/advisories/swagger-xss
- https://security.snyk.io/package/npm/swagger-ui/3.14.1
---

# Swagger-UI-XSS: 3.14.1<=Swagger-UI-XSS< 3.38.0

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fcQnbEv-GFoDIcVQ9QJB_v-U-3kaLKyj07mhiVke44nNjTr0DYZl7tbYu44DfhwQGe4NONFoCOqtZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Swagger-UI-XSS
- **收录日期**：2025-09-01
- **PoC 状态**：Not yet public

## 描述

swagger-ui使用了一个过时的库DomPurify，结合库的特性允许获得由查询参数控制的DOM型XSS,该漏洞允许攻击者在页面上注入任何属性的HTML元素 此漏洞 3.38.0 已经修复，建议受影响用户及时升级更新 Swagger UI 到最新版本。漏洞利用点为index.html?configUrl=xxx.json或index.html?url=xxx.yaml FoFa：icon_hash="-1180440057"

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/VictorNS69/swagger-ui-xss
- https://www.tenable.com/plugins/was/113267
- https://blog.vidocsecurity.com/blog/hacking-swagger-ui-from-xss-to-account-takeovers
- https://github.com/gilsgil/swagger-xss
- https://www.acunetix.com/vulnerabilities/web/swagger-ui-dom-xss-vulnerability/
- https://the-red.team/post/templates/swagger-xss/
- https://docs.ed-fi.org/reference/roadmap/advisories/swagger-xss
- https://security.snyk.io/package/npm/swagger-ui/3.14.1
