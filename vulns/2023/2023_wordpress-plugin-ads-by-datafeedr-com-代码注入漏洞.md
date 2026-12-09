---
title: WordPress Plugin Ads by datafeedr.com 代码注入漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: wordpress
product: WordPress
published: '2023-10-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4lUpEb2S17g7u6QNEyNwO-CFWSr86ArBg6WKQGOMZvP_eQlNp9g7zzMqzuU5e2-r9X8jc1LkgzjgW1VbKt81z_ik39ELymt7ZbUQZlHjs-11WFI
references:
- https://stack.chaitin.com/vuldb/detail/7f5e2800-f7d4-43a3-8dce-e088edfd8a84
---

# WordPress Plugin Ads by datafeedr.com 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4lUpEb2S17g7u6QNEyNwO-CFWSr86ArBg6WKQGOMZvP_eQlNp9g7zzMqzuU5e2-r9X8jc1LkgzjgW1VbKt81z_ik39ELymt7ZbUQZlHjs-11WFI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：WordPress
- **收录日期**：2023-10-30
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress Plugin Ads by datafeedr.com 1.1.3 版本及之前版本存在代码注入漏洞，该漏洞源于 dfads_ajax_load_ads 函数存在远程代码执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/7f5e2800-f7d4-43a3-8dce-e088edfd8a84
