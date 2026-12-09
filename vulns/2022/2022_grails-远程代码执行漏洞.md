---
title: Grails 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Grails
published: '2022-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nIOYo2Fr7ZDvZ2EnnIS7Rl71AriYbWqGhedgP5tzGifP8o0P6CW2FvGHZfWpPJRMdlLJr2dPXsAPKw
references:
- https://grails.apache.org/blog/2022-07-18-rce-vulnerability.html
- https://github.com/grails/grails-core/security/advisories/GHSA-6rh6-x8ww-9h97
- https://nvd.nist.gov/vuln/detail/CVE-2022-35912
- https://avd.aliyun.com/detail?id=AVD-2022-35912
- https://www.sentinelone.com/vulnerability-database/cve-2022-35912/
- https://github.com/grails/grails-core/issues/12626
- https://seclists.org/oss-sec/2022/q3/63
---

# Grails 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nIOYo2Fr7ZDvZ2EnnIS7Rl71AriYbWqGhedgP5tzGifP8o0P6CW2FvGHZfWpPJRMdlLJr2dPXsAPKw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Grails
- **收录日期**：2022-07-29
- **PoC 状态**：Not yet public

## 描述

Grails 框架支持data-binding，攻击者可构造恶意请求利用该机制获取到相关的 class loader，从而可执行任意代码控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://grails.apache.org/blog/2022-07-18-rce-vulnerability.html
- https://github.com/grails/grails-core/security/advisories/GHSA-6rh6-x8ww-9h97
- https://nvd.nist.gov/vuln/detail/CVE-2022-35912
- https://avd.aliyun.com/detail?id=AVD-2022-35912
- https://www.sentinelone.com/vulnerability-database/cve-2022-35912/
- https://github.com/grails/grails-core/issues/12626
- https://seclists.org/oss-sec/2022/q3/63
