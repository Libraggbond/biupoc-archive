---
title: WordPress WP_HTML_Token反序列化代码执行漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: wordpress
product: WordPress
published: '2025-07-22 15:37:47'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7lc-GaGdKErdV1z4_VeFbjPcpuYXMTVmm6DAdc7ZJFM0bsSJ46wkif2bpCJBNnF8XsCEP0n_OXz9ds0aRkJ2aGJ4KXKXZdZBJ2Z9bs8U1nk
references:
- https://github.com/y1ong/blog-timeline/issues/328
- https://cve.imfht.com/detail/CVE-2024-31211
- https://www.anquanke.com/post/id/291781
- https://avd.aliyun.com/detail?id=AVD-2024-31211
- https://www.cncso.com/wordpress-high-risk-remote-code-execution-vulnerability.html
- https://cn-sec.com/archives/2289897.html
- https://www.wordfence.com/blog/2023/12/psa-critical-pop-chain-allowing-remote-code-execution-patched-in-wordpress-6-4-2/
- https://nvd.nist.gov/vuln/detail/CVE-2024-31211
- https://www.bleepingcomputer.com/news/security/wordpress-fixes-pop-chain-exposing-websites-to-rce-attacks/
- https://github.com/WordPress/wordpress-develop/security/advisories/GHSA-m257-q4m5-j653
- https://fenrisk.com/gadgets-chain-in-wordpress
- https://www.sentinelone.com/vulnerability-database/cve-2024-31211/
---

# WordPress WP_HTML_Token反序列化代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7lc-GaGdKErdV1z4_VeFbjPcpuYXMTVmm6DAdc7ZJFM0bsSJ46wkif2bpCJBNnF8XsCEP0n_OXz9ds0aRkJ2aGJ4KXKXZdZBJ2Z9bs8U1nk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：WordPress
- **收录日期**：2025-07-22 15:37:47
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/y1ong/blog-timeline/issues/328
- https://cve.imfht.com/detail/CVE-2024-31211
- https://www.anquanke.com/post/id/291781
- https://avd.aliyun.com/detail?id=AVD-2024-31211
- https://www.cncso.com/wordpress-high-risk-remote-code-execution-vulnerability.html
- https://cn-sec.com/archives/2289897.html
- https://www.wordfence.com/blog/2023/12/psa-critical-pop-chain-allowing-remote-code-execution-patched-in-wordpress-6-4-2/
- https://nvd.nist.gov/vuln/detail/CVE-2024-31211
- https://www.bleepingcomputer.com/news/security/wordpress-fixes-pop-chain-exposing-websites-to-rce-attacks/
- https://github.com/WordPress/wordpress-develop/security/advisories/GHSA-m257-q4m5-j653
- https://fenrisk.com/gadgets-chain-in-wordpress
- https://www.sentinelone.com/vulnerability-database/cve-2024-31211/
