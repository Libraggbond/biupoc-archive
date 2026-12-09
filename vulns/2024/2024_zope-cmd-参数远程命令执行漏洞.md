---
title: Zope cmd 参数远程命令执行漏洞
cve: ''
severity: 高危
type: Injection
vendor: ''
product: Zope
published: '2024-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fKU-S_FBwF8hWmLuvXcg7_Xzp3v8rb4HpYc_5kPDhMO6TjU8_NUVQyE1S_6TzPdODqPLa4MUEsuUGw3K3wWkmjsM
references:
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:MISC:ZOPE-CMD-RCE.html
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=26224
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-1947.html/
- https://www.exploit-db.com/exploits/18262
- https://www.anquanke.com/post/id/229611
- https://zhuanlan.zhihu.com/p/685327018
---

# Zope cmd 参数远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fKU-S_FBwF8hWmLuvXcg7_Xzp3v8rb4HpYc_5kPDhMO6TjU8_NUVQyE1S_6TzPdODqPLa4MUEsuUGw3K3wWkmjsM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：Zope
- **收录日期**：2024-04-11
- **PoC 状态**：Not yet public

## 描述

Zope是Zope公司的一款开源的基于Python的Web应用服务器。Zope存在远程命令注入漏洞，是由于没有对用户输入到cmd参数的数据做严格校验导致。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:MISC:ZOPE-CMD-RCE.html
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=26224
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-1947.html/
- https://www.exploit-db.com/exploits/18262
- https://www.anquanke.com/post/id/229611
- https://zhuanlan.zhihu.com/p/685327018
