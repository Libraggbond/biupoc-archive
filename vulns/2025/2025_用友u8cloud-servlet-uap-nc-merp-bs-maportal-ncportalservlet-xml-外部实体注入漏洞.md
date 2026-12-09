---
title: 用友U8Cloud /servlet/~uap/nc.merp.bs.maportal.NCPortalServlet XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入,两高一弱2025
vendor: 用友
product: 用友U8Cloud
published: '2025-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wRsDFVcg4GbGQFFUNmRbf9V733a9LmGvpbKGzzYeT6x7rXpLnYIpzznBO3qSSTZLPIbVGQ9Z6epC4J5Mga-lgX1aILV3wR_aS8HvZvj3hSEBeoQtcutXmX7rQnJH5zbHCh65IaIn60bWah6PWyJzMw
references:
- https://mdr.skyeye.qianxin.com/forum/article/722
- https://cn-sec.com/archives/2416894.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00733
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://www.gm7.org/archives/32778
---

# 用友U8Cloud /servlet/~uap/nc.merp.bs.maportal.NCPortalServlet XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wRsDFVcg4GbGQFFUNmRbf9V733a9LmGvpbKGzzYeT6x7rXpLnYIpzznBO3qSSTZLPIbVGQ9Z6epC4J5Mga-lgX1aILV3wR_aS8HvZvj3hSEBeoQtcutXmX7rQnJH5zbHCh65IaIn60bWah6PWyJzMw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入,两高一弱2025
- **影响产品**：用友U8Cloud
- **收录日期**：2025-08-29
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud的NCPortalServlet存在XXE漏洞，攻击者可以通过构造恶意的XML数据，利用外部实体注入（XXE）技术读取服务器上的敏感文件或执行其他未授权操作，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mdr.skyeye.qianxin.com/forum/article/722
- https://cn-sec.com/archives/2416894.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00733
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://www.gm7.org/archives/32778
