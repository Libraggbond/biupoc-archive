---
title: Tosei Self-service Washing Machine /cgi-bin/conf_monitor.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: Tosei
published: '2026-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YjmICcgAyt4YOe5lrv6bMtkU2VCme8N6WxR4pLScgtkWrwPT4YpS_S0koxdIOsTfxYTAKvHGZojvFvpBauljwUGWeGSkZ10ZBydqJWx-AVOp7gpsa8jitAZXSzi02bFxrXZxE2_ziw
references:
- https://github.com/advisories/GHSA-4833-xmjg-923x
- https://vuldb.com/?id.346121
- https://cve.imfht.com/vendor/Tosei?lang=en
---

# Tosei Self-service Washing Machine /cgi-bin/conf_monitor.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YjmICcgAyt4YOe5lrv6bMtkU2VCme8N6WxR4pLScgtkWrwPT4YpS_S0koxdIOsTfxYTAKvHGZojvFvpBauljwUGWeGSkZ10ZBydqJWx-AVOp7gpsa8jitAZXSzi02bFxrXZxE2_ziw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：Tosei
- **收录日期**：2026-03-09
- **PoC 状态**：Not yet public

## 描述

Tosei 自助洗衣机 /cgi-bin/conf_monitor.php 接口存在命令执行漏洞。通过提交的请求参数，尤其是 DevId 字段中包含的命令注入片段（如 ;echo 4f8A &amp;&amp; whoami &amp;&amp; echo 4f8A;），攻击者可在服务端执行任意命令。该利用可通过 POST 请求远程触发，且厂商尚未给出回应。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-4833-xmjg-923x
- https://vuldb.com/?id.346121
- https://cve.imfht.com/vendor/Tosei?lang=en
