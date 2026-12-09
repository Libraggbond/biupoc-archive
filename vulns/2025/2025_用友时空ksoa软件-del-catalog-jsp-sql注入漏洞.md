---
title: 用友时空KSOA软件 del_catalog.jsp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友时空KSOA软件
published: '2025-08-14 16:00:42'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nDbEWQ7h1zIID_m8lsty995nyuVAzRxToZQf3zxlUzrbXzGmN_17fQ2S7ldj0pwpF9YKrW54pbFSmF5ml-HdmhzkBPcHWMvvK1KLcMxhRZKk
references:
- https://ddpoc.com/DVB-2025-9983.html
- https://czopto.clicksun.com.cn/mis/bbs/topiclist_mb.asp?topage=53&bd=3&action=
- https://date24www.clicksun.com.cn/mis/bbs/index.asp?topage=108&bd=&action=
- https://www.gm7.org/archives/42321
- https://www.cnblogs.com/fengzun/articles/18335753
- https://zhuanlan.zhihu.com/p/658151338
- https://stack.chaitin.com/vuldb/detail/20e8c920-522d-4b85-814f-fa72c385f83d
- https://cn-sec.com/archives/4732204.html
- https://blog.csdn.net/qq_36618918/article/details/135295845
- https://github.com/Nriver/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA-linkadd.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 用友时空KSOA软件 del_catalog.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nDbEWQ7h1zIID_m8lsty995nyuVAzRxToZQf3zxlUzrbXzGmN_17fQ2S7ldj0pwpF9YKrW54pbFSmF5ml-HdmhzkBPcHWMvvK1KLcMxhRZKk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友时空KSOA软件
- **收录日期**：2025-08-14 16:00:42
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9983.html
- https://czopto.clicksun.com.cn/mis/bbs/topiclist_mb.asp?topage=53&bd=3&action=
- https://date24www.clicksun.com.cn/mis/bbs/index.asp?topage=108&bd=&action=
- https://www.gm7.org/archives/42321
- https://www.cnblogs.com/fengzun/articles/18335753
- https://zhuanlan.zhihu.com/p/658151338
- https://stack.chaitin.com/vuldb/detail/20e8c920-522d-4b85-814f-fa72c385f83d
- https://cn-sec.com/archives/4732204.html
- https://blog.csdn.net/qq_36618918/article/details/135295845
- https://github.com/Nriver/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA-linkadd.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
