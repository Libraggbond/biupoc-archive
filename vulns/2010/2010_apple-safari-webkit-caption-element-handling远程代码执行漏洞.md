---
title: Apple Safari WebKit Caption Element Handling远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: apple
product: Safari
published: '2010-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nhdijninl65PVE_WnWnQwFhGcYF0rz-7PuCChvMGSpX0v9hOBRhZq6U1YtgyRUwIwOlBeAm-DYkP1HqY2awEVVKoThK-wxUQW_WVCKPx42DRFHalhscHkt3ZvpStwQg
references:
- https://support.apple.com/en-us/125892
- https://logstail.com/blog/apple-safari-remote-code-execution-vulnerability/
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:SAFARI:CHARSET-XFORM.html
- https://socprime.com/blog/cve-2025-14174-vulnerability/
- https://www.rescana.com/post/apple-urgently-patches-webkit-zero-day-vulnerabilities-exploited-in-targeted-attacks-affecting-ios
- https://nsfocusglobal.com/apple-webkit-remote-code-execution-vulnerability-cvs-2023-37450-notification/
- https://www.secrss.com/articles/56520
- https://app.opencve.io/cve/?product=webkit&vendor=apple
---

# Apple Safari WebKit Caption Element Handling远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nhdijninl65PVE_WnWnQwFhGcYF0rz-7PuCChvMGSpX0v9hOBRhZq6U1YtgyRUwIwOlBeAm-DYkP1HqY2awEVVKoThK-wxUQW_WVCKPx42DRFHalhscHkt3ZvpStwQg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Safari
- **收录日期**：2010-06-12
- **PoC 状态**：Not yet public

## 描述

Apple Apple Safari是美国苹果（Apple）公司开发的一款Web浏览器，是Mac OS X和iOS操作系统附带的默认浏览器。 Windows和Mac OS X上运行的Apple Safari的WebKit存在释放后使用漏洞，远程攻击者可利用包含标题元素的的向量执行任意代码或引发拒绝服务(应用程序崩溃)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.apple.com/en-us/125892
- https://logstail.com/blog/apple-safari-remote-code-execution-vulnerability/
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:SAFARI:CHARSET-XFORM.html
- https://socprime.com/blog/cve-2025-14174-vulnerability/
- https://www.rescana.com/post/apple-urgently-patches-webkit-zero-day-vulnerabilities-exploited-in-targeted-attacks-affecting-ios
- https://nsfocusglobal.com/apple-webkit-remote-code-execution-vulnerability-cvs-2023-37450-notification/
- https://www.secrss.com/articles/56520
- https://app.opencve.io/cve/?product=webkit&vendor=apple
