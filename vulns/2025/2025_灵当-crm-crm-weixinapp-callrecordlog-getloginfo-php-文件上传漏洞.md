---
title: 灵当 CRM /crm/WeiXinApp/CallRecordLog/getLogInfo.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2025
vendor: 灵当
product: 灵当CRM
published: '2025-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W3ZxWebrPWjAXmuGH7gXxB5snypDKqwEbmQObCqyPgsSC4OOIBHAMys6lcYmro1fIZQcr5bWgoE5SS5njZ26Rmgg4XVb6BBcAMXh-XX9TvJRXaYivhU1ooFRwxnopwqxohk
references:
- https://github.com/1424306324/-CRM-getLogInfo.php-RCE-poc
- https://github.com/1424306324/lingdang_RCE
- https://github.com/kk12-30/2025hvv
- https://www.ddpoc.com/DVB-2024-5854.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://mrxn.net/jswz/51mis-upload-rce.html
- https://cn-sec.com/archives/3214002.html
---

# 灵当 CRM /crm/WeiXinApp/CallRecordLog/getLogInfo.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W3ZxWebrPWjAXmuGH7gXxB5snypDKqwEbmQObCqyPgsSC4OOIBHAMys6lcYmro1fIZQcr5bWgoE5SS5njZ26Rmgg4XVb6BBcAMXh-XX9TvJRXaYivhU1ooFRwxnopwqxohk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2025
- **影响产品**：灵当CRM
- **收录日期**：2025-07-14
- **PoC 状态**：Not yet public

## 描述

灵当 CRM 存在文件上传漏洞，攻击者可以通过向 /crm/WeiXinApp/CallRecordLog/getLogInfo.php 接口发送特制的请求包上传恶意文件，从而在服务器上执行任意代码，可能导致敏感信息泄露、数据篡改或服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/1424306324/-CRM-getLogInfo.php-RCE-poc
- https://github.com/1424306324/lingdang_RCE
- https://github.com/kk12-30/2025hvv
- https://www.ddpoc.com/DVB-2024-5854.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://mrxn.net/jswz/51mis-upload-rce.html
- https://cn-sec.com/archives/3214002.html
