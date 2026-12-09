---
title: 用友时空 KSOA lookover.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: 用友时空KSOA
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YoMs_Fbs69BF4So74ABPMapQC5LwDHKhZ9jxSI-HQADaF-cwhuYO4O2UHYSJUFbvVUlw1XLm9WJk4DymDV0RCMxBD4wXo28q2kw
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PreviewKPQT.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17775843.html
- https://zhuanlan.zhihu.com/p/658151338
- https://blog.csdn.net/qq_36618918/article/details/135295845
- https://www.cnblogs.com/fengzun/articles/18335753
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA-linkadd.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/poc/DVB-2023-4909.html
- https://stack.chaitin.com/vuldb/detail/efe7257f-2bd0-4e07-8272-e175064347ad
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA-imagefield%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xiaofengdada/article/details/133418835
---

# 用友时空 KSOA lookover.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YoMs_Fbs69BF4So74ABPMapQC5LwDHKhZ9jxSI-HQADaF-cwhuYO4O2UHYSJUFbvVUlw1XLm9WJk4DymDV0RCMxBD4wXo28q2kw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友时空KSOA
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

用友时空 KSOA 是建立在 SOA 理念指导下研发的新一代产品，是根据流通企业前沿的 IT 需求推出的统一的 IT 基础架构，它可以让流通企业各个时期建立的 IT 系统之间彼此轻松对话。用友时空 KSOA 系统 lookover.jsp 接口处存在 SQL 注入漏洞，未经身份验证的远程攻击者可以利用该漏洞获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PreviewKPQT.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17775843.html
- https://zhuanlan.zhihu.com/p/658151338
- https://blog.csdn.net/qq_36618918/article/details/135295845
- https://www.cnblogs.com/fengzun/articles/18335753
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA-linkadd.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/poc/DVB-2023-4909.html
- https://stack.chaitin.com/vuldb/detail/efe7257f-2bd0-4e07-8272-e175064347ad
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA-imagefield%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xiaofengdada/article/details/133418835
