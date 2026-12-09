---
title: 金蝶天燕 /ormrpc/services/ServiceFactoryService 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行,两高一弱2025
vendor: 金蝶
product: 金蝶天燕
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1zb1oXAbu_ti4Mc8-2EuEOZZTl4xYxjNtKJBRv0gViWOzhixKgK_CWnNQwPF4GXKB_0iINAidE9zaggfKiZB6tGb5M65xKTdHh0ISuDzrR2qEnPxG8MS
references:
- https://telemetr.io/ar/channels/2135052918-ldfxxxxxxxx/posts
- https://www.secrss.com/articles/61959
- https://blog.csdn.net/qq_33608000/article/details/136713687
- https://apusic.com/view-477-111.html
- https://www.aqtd.com/nd.jsp?id=5608
- https://bdziyi.com/53963/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/4249525215
- https://vuldb.com/?submit.601207
- https://nvd.nist.gov/vuln/detail/CVE-2025-6761
---

# 金蝶天燕 /ormrpc/services/ServiceFactoryService 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1zb1oXAbu_ti4Mc8-2EuEOZZTl4xYxjNtKJBRv0gViWOzhixKgK_CWnNQwPF4GXKB_0iINAidE9zaggfKiZB6tGb5M65xKTdHh0ISuDzrR2qEnPxG8MS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行,两高一弱2025
- **影响产品**：金蝶天燕
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

金蝶天燕是一款企业级应用服务器，广泛应用于企业信息化建设中。该漏洞存在于/ormrpc/services/ServiceFactoryService接口，攻击者可以通过发送特制的SOAP请求，利用JNDI注入实现远程命令执行，可能导致服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://telemetr.io/ar/channels/2135052918-ldfxxxxxxxx/posts
- https://www.secrss.com/articles/61959
- https://blog.csdn.net/qq_33608000/article/details/136713687
- https://apusic.com/view-477-111.html
- https://www.aqtd.com/nd.jsp?id=5608
- https://bdziyi.com/53963/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/4249525215
- https://vuldb.com/?submit.601207
- https://nvd.nist.gov/vuln/detail/CVE-2025-6761
