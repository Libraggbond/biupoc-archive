---
title: 若依管理系统 /monitor/cache/getNames 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 若依管理系统
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HcBECpsdc59UIj0cQGcjXUwQrPdHWQH3szypRbRGi_jJxcdbnlbL9ydoeVYNNg5txHbUfFFvsn36KzRzd07-ca1AEtFtopf3SQZzp_Yqv3Y24TjALlKVOw
references:
- https://www.cnblogs.com/backlion/p/18896463
- https://zhuanlan.zhihu.com/p/700105607
- https://www.ihonker.com/thread-33318-1-1.html
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/RuoYi.md
- https://blog.csdn.net/qq_32808455/article/details/135579745
- https://www.cnblogs.com/Fluorescence-tjy/p/16045081.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-14856
- https://github.com/advisories/GHSA-m5wr-8mwj-cqpw
- https://www.cvedetails.com/cve/CVE-2025-14856/
- https://radar.offseq.com/threat/cve-2025-14856-code-injection-in-yproject-ruoyi-86a8b163
- https://github.com/luelueking/RuoYi-v4.7.8-RCE-POC
- https://cn-sec.com/archives/3932360.html
---

# 若依管理系统 /monitor/cache/getNames 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HcBECpsdc59UIj0cQGcjXUwQrPdHWQH3szypRbRGi_jJxcdbnlbL9ydoeVYNNg5txHbUfFFvsn36KzRzd07-ca1AEtFtopf3SQZzp_Yqv3Y24TjALlKVOw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：若依管理系统
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

若依管理系统存在一个严重的命令执行漏洞。攻击者可以通过构造恶意请求，在受影响的系统中执行任意命令，可能导致服务器被完全控制、数据泄露以及系统崩溃等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/backlion/p/18896463
- https://zhuanlan.zhihu.com/p/700105607
- https://www.ihonker.com/thread-33318-1-1.html
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/RuoYi.md
- https://blog.csdn.net/qq_32808455/article/details/135579745
- https://www.cnblogs.com/Fluorescence-tjy/p/16045081.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-14856
- https://github.com/advisories/GHSA-m5wr-8mwj-cqpw
- https://www.cvedetails.com/cve/CVE-2025-14856/
- https://radar.offseq.com/threat/cve-2025-14856-code-injection-in-yproject-ruoyi-86a8b163
- https://github.com/luelueking/RuoYi-v4.7.8-RCE-POC
- https://cn-sec.com/archives/3932360.html
