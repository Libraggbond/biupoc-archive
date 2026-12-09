---
title: Microsoft IE属性删除远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft IE
published: '2012-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3wiU5keP7Lz_TjvW-0drWWOhbgPRWLLGfh5bGRBmT20TRXmSSd17xk6XGIJGzxST9aUvCnytt0MsgiaHrSBxLPMrr5GUe2SWuByb
references:
- https://www.linuxidc.com/Linux/2012-07/64991.htm
- https://www.nsfocus.net/vulndb/19958
- https://cve.imfht.com/detail/CVE-2012-1524?lang=en
- https://www.51cto.com/article/180237.html
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2012/ms12-023
---

# Microsoft IE属性删除远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3wiU5keP7Lz_TjvW-0drWWOhbgPRWLLGfh5bGRBmT20TRXmSSd17xk6XGIJGzxST9aUvCnytt0MsgiaHrSBxLPMrr5GUe2SWuByb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft IE
- **收录日期**：2012-07-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer（IE）是美国微软（Microsoft）公司开发的一款Web浏览器，是Windows操作系统附带的默认浏览器。 Microsoft IE 9浏览器中存在漏洞，该漏洞源于未正确处理内存中的对象。远程攻击者可利用该漏洞通过访问删除的对象执行任意代码。又名‘属性删除远程代码执行漏洞’。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.linuxidc.com/Linux/2012-07/64991.htm
- https://www.nsfocus.net/vulndb/19958
- https://cve.imfht.com/detail/CVE-2012-1524?lang=en
- https://www.51cto.com/article/180237.html
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2012/ms12-023
