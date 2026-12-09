---
title: 用友时空KSOA软件 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友时空KSOA
published: '2024-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z1UvrqJQK0PVxqaHhtMcmDwXtsofQkfNa9GCod0-Io5Jh8Vd7mBFT2PRMHwryf3HNVyy5o4cgPbZzfFYLU6QQE0
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZP.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/658151338
- https://stack.chaitin.com/vuldb/detail/20e8c920-522d-4b85-814f-fa72c385f83d
- https://www.cnblogs.com/pursue-security/p/17684767.html
- https://bbs.decoyit.com/thread-587-1-1.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PreviewKPQT.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135295845
- https://www.ddpoc.com/DVB-2023-4892.html
- https://www.secevery.com/toBugInfo?id=1860932651190108161
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E5%AD%98%E5%9C%A8PayBill%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/3005447.html
- https://www.cnblogs.com/pursue-security/p/17775843.html
- https://gitea.com/Run0nceEx/POC
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E6%8E%A5%E5%8F%A3com.sksoft.bill.QueryService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43981050/article/details/133267444
- https://doc.mbalib.com/view/69e17b2551aa74bd58dff88b966db098.html
- https://www.ddpoc.com/poc/DVB-2023-4909.html
---

# 用友时空KSOA软件 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z1UvrqJQK0PVxqaHhtMcmDwXtsofQkfNa9GCod0-Io5Jh8Vd7mBFT2PRMHwryf3HNVyy5o4cgPbZzfFYLU6QQE0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友时空KSOA
- **收录日期**：2024-08-29
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZP.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/658151338
- https://stack.chaitin.com/vuldb/detail/20e8c920-522d-4b85-814f-fa72c385f83d
- https://www.cnblogs.com/pursue-security/p/17684767.html
- https://bbs.decoyit.com/thread-587-1-1.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PreviewKPQT.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135295845
- https://www.ddpoc.com/DVB-2023-4892.html
- https://www.secevery.com/toBugInfo?id=1860932651190108161
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E5%AD%98%E5%9C%A8PayBill%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/3005447.html
- https://www.cnblogs.com/pursue-security/p/17775843.html
- https://gitea.com/Run0nceEx/POC
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E6%8E%A5%E5%8F%A3com.sksoft.bill.QueryService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43981050/article/details/133267444
- https://doc.mbalib.com/view/69e17b2551aa74bd58dff88b966db098.html
- https://www.ddpoc.com/poc/DVB-2023-4909.html
