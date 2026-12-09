---
title: WordPress plugin Pricing Tables WordPress Plugin – Easy Pricing Tables 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YlTSisWCjjPhzsV_ksmzU-Ee8HnNNa20skzOFdZgxBenlDZN61yicQH5WccNdu080Wf_H6dHQckmvR-s-EaC5tM7oitISNNB_DsnhQxrUsRbaBo2SpygnBxMb_I
references: []
---

# WordPress plugin Pricing Tables WordPress Plugin – Easy Pricing Tables 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YlTSisWCjjPhzsV_ksmzU-Ee8HnNNa20skzOFdZgxBenlDZN61yicQH5WccNdu080Wf_H6dHQckmvR-s-EaC5tM7oitISNNB_DsnhQxrUsRbaBo2SpygnBxMb_I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Pricing Tables WordPress Plugin – Easy Pricing Tables 3.2.5版本及之前版本存在跨站脚本漏洞，该漏洞源于使用add_query_arg时未对URL进行适当转义，导致反射型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
