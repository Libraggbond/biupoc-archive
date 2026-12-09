---
title: WordPress plugin Related Posts Lite 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress plugin Related Posts Lite
published: '2025-09-02 00:04:46'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6I4qHYeJ81YDehle76OtlY1MdK5R6yyHsR6c8GK8lMpfD62zYomCB1BNpe-3a3VHhll9yFwUein74jHq7k_f8qaEhckWIsCSpi7oO3gY8FD1_9GQ2Eey
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/related-posts-lite/related-posts-lite-112-cross-site-request-forgery
- https://www.cve.org/CVERecord?id=CVE-2025-9618
- https://nvd.nist.gov/vuln/detail/CVE-2025-9618
- https://github.com/advisories/GHSA-54qx-m7wc-j575
- https://hackhalt.com/threat/cve-2025-9618/
---

# WordPress plugin Related Posts Lite 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6I4qHYeJ81YDehle76OtlY1MdK5R6yyHsR6c8GK8lMpfD62zYomCB1BNpe-3a3VHhll9yFwUein74jHq7k_f8qaEhckWIsCSpi7oO3gY8FD1_9GQ2Eey) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress plugin Related Posts Lite
- **收录日期**：2025-09-02 00:04:46
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Related Posts Lite 1.12及之前版本存在跨站请求伪造漏洞，该漏洞源于缺少或错误的随机数验证，可能导致跨站请求伪造攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/related-posts-lite/related-posts-lite-112-cross-site-request-forgery
- https://www.cve.org/CVERecord?id=CVE-2025-9618
- https://nvd.nist.gov/vuln/detail/CVE-2025-9618
- https://github.com/advisories/GHSA-54qx-m7wc-j575
- https://hackhalt.com/threat/cve-2025-9618/
