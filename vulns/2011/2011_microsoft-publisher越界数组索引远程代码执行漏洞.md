---
title: Microsoft Publisher越界数组索引远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: microsoft
product: Microsoft Publisher
published: '2011-12-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/30vVWqIv9n0-QSDu5udSvNQM1XsZ8Tva1XD0LxNrdV7SgJR-q2SDfwatYpJaonLUcVX86yNHnbjdIsfXcSHnZ2h18QhvOfeNV8ktIL_yUbkWD5TmcZit2w
references:
- https://www.nsfocus.net/vulndb/18320
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-091
- https://nvd.nist.gov/vuln/detail/CVE-2011-3410
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-1415.html/
- https://www.kb.cert.org/vuls/id/361441
- https://support.microsoft.com/zh-cn/topic/ms10-103-microsoft-publisher-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-582a5dbf-e778-b12f-e9b2-11a685fe3310
- https://www.cve.org/CVERecord?id=CVE-2011-3410
---

# Microsoft Publisher越界数组索引远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/30vVWqIv9n0-QSDu5udSvNQM1XsZ8Tva1XD0LxNrdV7SgJR-q2SDfwatYpJaonLUcVX86yNHnbjdIsfXcSHnZ2h18QhvOfeNV8ktIL_yUbkWD5TmcZit2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft Publisher
- **收录日期**：2011-12-14
- **PoC 状态**：Not yet public

## 描述

Microsoft Publisher是微软公司发行的桌面出版应用软件。 Microsoft Publisher处理特制.pub文件的方式中存在远程代码执行漏洞。攻击者可利用该漏洞以当前用户权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/18320
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-091
- https://nvd.nist.gov/vuln/detail/CVE-2011-3410
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-1415.html/
- https://www.kb.cert.org/vuls/id/361441
- https://support.microsoft.com/zh-cn/topic/ms10-103-microsoft-publisher-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-582a5dbf-e778-b12f-e9b2-11a685fe3310
- https://www.cve.org/CVERecord?id=CVE-2011-3410
