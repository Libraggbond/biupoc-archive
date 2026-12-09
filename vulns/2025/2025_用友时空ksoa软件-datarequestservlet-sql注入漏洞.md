---
title: 用友时空KSOA软件 DataRequestServlet SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友时空KSOA
published: '2025-01-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v0JNB0EEI-hZYjG8FVB2XEZeSiyXOGHQ7WbEANujKq4N7sAoXQLHmRQTJvY7ig_DOfbAAU-UIh4ip8PNpZsJWkNfOnEWAsbtu-VjxHqL9raszKPN
references:
- https://www.secevery.com/toBugInfo?id=1860932651190108161
- https://stack.chaitin.com/vuldb/detail/20e8c920-522d-4b85-814f-fa72c385f83d
- https://github.com/ibaiw/2023Hvv/blob/main/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BA%20KSOA%20servletimagefield%20%E6%96%87%E4%BB%B6%20sKeyvalue%20%E5%8F%82%E6%95%B0SQL%20%E6%B3%A8%E5%85%A5.md
- https://blog.csdn.net/qq_36618918/article/details/135295845
- https://zhuanlan.zhihu.com/p/658151338
- https://bbs.decoyit.com/thread-587-1-1.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3fillKP.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/fengzun/articles/18335753
- https://www.ddpoc.com/poc/DVB-2023-4909.html
- https://cn-sec.com/archives/1963137.html
- https://cn-sec.com/archives/2491979.html
- https://www.cnblogs.com/pursue-security/p/17684767.html
- https://github.com/thatformat/Hvv2023/blob/main/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BA%20KSOATaskRequestServlet%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.txt
---

# 用友时空KSOA软件 DataRequestServlet SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v0JNB0EEI-hZYjG8FVB2XEZeSiyXOGHQ7WbEANujKq4N7sAoXQLHmRQTJvY7ig_DOfbAAU-UIh4ip8PNpZsJWkNfOnEWAsbtu-VjxHqL9raszKPN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友时空KSOA
- **收录日期**：2025-01-20
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1860932651190108161
- https://stack.chaitin.com/vuldb/detail/20e8c920-522d-4b85-814f-fa72c385f83d
- https://github.com/ibaiw/2023Hvv/blob/main/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BA%20KSOA%20servletimagefield%20%E6%96%87%E4%BB%B6%20sKeyvalue%20%E5%8F%82%E6%95%B0SQL%20%E6%B3%A8%E5%85%A5.md
- https://blog.csdn.net/qq_36618918/article/details/135295845
- https://zhuanlan.zhihu.com/p/658151338
- https://bbs.decoyit.com/thread-587-1-1.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3fillKP.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/fengzun/articles/18335753
- https://www.ddpoc.com/poc/DVB-2023-4909.html
- https://cn-sec.com/archives/1963137.html
- https://cn-sec.com/archives/2491979.html
- https://www.cnblogs.com/pursue-security/p/17684767.html
- https://github.com/thatformat/Hvv2023/blob/main/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BA%20KSOATaskRequestServlet%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.txt
