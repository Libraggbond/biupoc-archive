---
title: wordpress 4.7.0-4.7.1 Json API-未授权内容注入
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: wordpress
product: WordPress
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kOEyQhbCtJCkTNDQqanKpBXqtil3EVjdamkJfGCSQ3sBzeCCZWLzK5iapfzJkcQzM90q1kIJmcaH4BpHGBCcrzqSlUGCAI-fX9kx
references:
- https://www.ddpoc.com/DVB-2021-1686.html
---

# wordpress 4.7.0-4.7.1 Json API-未授权内容注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kOEyQhbCtJCkTNDQqanKpBXqtil3EVjdamkJfGCSQ3sBzeCCZWLzK5iapfzJkcQzM90q1kIJmcaH4BpHGBCcrzqSlUGCAI-fX9kx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：WordPress
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】wordpress 【涉及版本】4.7.0-4.7.1 Json API 【漏洞描述】WordPress是使用PHP语言开发的博客平台，用户可以在支持PHP和MySQL数据库的服务器上架设属于自己的网站。也可以把WordPress当作一个内容管理系统（CMS）来使用。该漏洞可以导致攻击者在未验证的情况下修改任意文章或者页面内容，导致被用来做seo优化，散步垃圾信息等危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1686.html
