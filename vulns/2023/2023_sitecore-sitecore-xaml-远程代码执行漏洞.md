---
title: SiteCore sitecore_xaml 远程代码执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: sitecore
product: Sitecore
published: '2023-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8RjwXMo8IQS2UKPTA4_2d6lq-x4ZzV035-5FWl_ihZ3zL15qNRB5wos7qGSbWq404jmgWZYB5Z_g6SbxCPyy0h-WIixflxk
references:
- https://zone.ci/aliyun/ali_nvd/27549.html
- https://support.sitecore.com/kb?id=kb_article_view&sysparm_article=KB1002979
- https://www.assetnote.io/resources/research/leveraging-an-order-of-operations-bug-to-achieve-rce-in-sitecore-8-x---10-x/
- https://github.com/0xr2r/Sitecore-Remote-Code-Execution
- https://code-white.com/blog/exploiting-asp.net-templateparser-part-1/
- https://www.exploit-db.com/exploits/51876
- https://medium.com/@nilayp799/reverse-engineering-sitecore-vulnerabilities-1-5c2463e5ef14
- https://nvd.nist.gov/vuln/detail/CVE-2023-35813
- https://labs.watchtowr.com/cache-me-if-you-can-sitecore-experience-platform-cache-poisoning-to-rce/
- https://slcyber.io/research-center/sitecore-unsafe-deserialisation-again-cve-2025-27218/
---

# SiteCore sitecore_xaml 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8RjwXMo8IQS2UKPTA4_2d6lq-x4ZzV035-5FWl_ihZ3zL15qNRB5wos7qGSbWq404jmgWZYB5Z_g6SbxCPyy0h-WIixflxk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Sitecore
- **收录日期**：2023-06-28
- **PoC 状态**：Not yet public

## 描述

sitecore是一套流行的CMS建站程序。2023年9月，互联网上披露其存在前台代码执行漏洞，攻击者可构造恶意请求，造成敏感信息泄漏或代码执行。官方已发布安全更新，建议升级至最新版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/27549.html
- https://support.sitecore.com/kb?id=kb_article_view&sysparm_article=KB1002979
- https://www.assetnote.io/resources/research/leveraging-an-order-of-operations-bug-to-achieve-rce-in-sitecore-8-x---10-x/
- https://github.com/0xr2r/Sitecore-Remote-Code-Execution
- https://code-white.com/blog/exploiting-asp.net-templateparser-part-1/
- https://www.exploit-db.com/exploits/51876
- https://medium.com/@nilayp799/reverse-engineering-sitecore-vulnerabilities-1-5c2463e5ef14
- https://nvd.nist.gov/vuln/detail/CVE-2023-35813
- https://labs.watchtowr.com/cache-me-if-you-can-sitecore-experience-platform-cache-poisoning-to-rce/
- https://slcyber.io/research-center/sitecore-unsafe-deserialisation-again-cve-2025-27218/
