---
title: PbootCMS list SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: pbootcms
product: PbootCMS
published: '2024-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WHkHYhSBGE2xbs87l0GP_ESP8ZYRLgXIbyHtIHjLw3ALOKNzWtRucJ-QO6PQuvakI2ekkeG_
references:
- https://bbs.kanxue.com/thread-284985.htm
- https://www.secevery.com/toBugInfo?id=1864624482201419777
- https://blog.csdn.net/weixin_30415113/article/details/99224450
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/PbootCMS/%EF%BC%88CVE-2018-16357%EF%BC%89PbootCMS%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/books/PbootCMS%203.0.4%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.pdf
- https://cloud.tencent.com/developer/article/2469612
- https://nosec.org/m/share/2001.html
- https://www.cnblogs.com/huweishen/p/18705013
- https://juejin.cn/post/7089276754858082335
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/PbootCMS/PbootCMS%20sql%E6%B3%A8%E5%85%A5/
- https://www.modb.pro/db/186860
- https://www.4hou.com/posts/zAYO
- https://cloud.tencent.com/developer/article/2328614
- https://peiqi.wgpsec.org/wiki/cms/PbootCMS/PbootCMS%20search%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://app.opencve.io/cve/?vendor=pbootcms
- https://vuldb.com/vuln/313236
---

# PbootCMS list SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WHkHYhSBGE2xbs87l0GP_ESP8ZYRLgXIbyHtIHjLw3ALOKNzWtRucJ-QO6PQuvakI2ekkeG_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：PbootCMS
- **收录日期**：2024-12-05
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bbs.kanxue.com/thread-284985.htm
- https://www.secevery.com/toBugInfo?id=1864624482201419777
- https://blog.csdn.net/weixin_30415113/article/details/99224450
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/PbootCMS/%EF%BC%88CVE-2018-16357%EF%BC%89PbootCMS%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/books/PbootCMS%203.0.4%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.pdf
- https://cloud.tencent.com/developer/article/2469612
- https://nosec.org/m/share/2001.html
- https://www.cnblogs.com/huweishen/p/18705013
- https://juejin.cn/post/7089276754858082335
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/PbootCMS/PbootCMS%20sql%E6%B3%A8%E5%85%A5/
- https://www.modb.pro/db/186860
- https://www.4hou.com/posts/zAYO
- https://cloud.tencent.com/developer/article/2328614
- https://peiqi.wgpsec.org/wiki/cms/PbootCMS/PbootCMS%20search%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://app.opencve.io/cve/?vendor=pbootcms
- https://vuldb.com/vuln/313236
