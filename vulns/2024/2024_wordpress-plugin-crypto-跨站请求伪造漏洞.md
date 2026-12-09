---
title: WordPress plugin Crypto 跨站请求伪造漏洞
cve: ''
severity: 高危
type: CSRF
vendor: wordpress
product: WordPress
published: '2024-10-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/J6k8SfIy_DE5KgU3LYNKTuwEQ-GGXZ9diKxyYNWATYbxPctWdynvBM1ejdVI87SMvncrzeGFidBPUBWz_4OEnmcyPDcBFKgALtx1
references: []
---

# WordPress plugin Crypto 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J6k8SfIy_DE5KgU3LYNKTuwEQ-GGXZ9diKxyYNWATYbxPctWdynvBM1ejdVI87SMvncrzeGFidBPUBWz_4OEnmcyPDcBFKgALtx1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2024-10-31
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Crypto 2.15版本存在跨站请求伪造漏洞，该漏洞源于“crypto_connect_ajax_process::check”函数中缺少随机数验证。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
