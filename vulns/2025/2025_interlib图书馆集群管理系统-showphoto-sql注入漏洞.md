---
title: Interlib图书馆集群管理系统 showPhoto SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Interlib
published: '2025-04-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4HctxDEtGIfWS5yx50rrVLwqXS07J75OUefSCVpra8eCg-VikK0QysOkEAGF1T0XedO04vYiULmlT2XBN9Jfb2N1ri8XnYHd48Ziqfc9ryhMTHXfSSqgaQ
references:
- https://www.secevery.com/toBugInfo?id=1909523964978053122
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-48952
- https://github.com/zan8in/wy876-POC/blob/main/%E5%B9%BF%E5%B7%9E%E5%9B%BE%E5%88%9B%E5%9B%BE%E4%B9%A6%E9%A6%86%E9%9B%86%E7%BE%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%B9%BF%E5%B7%9E%E5%9B%BE%E5%88%9B%E5%9B%BE%E4%B9%A6%E9%A6%86%E9%9B%86%E7%BE%A4%E7%B3%BB%E7%BB%9FWebBookNew%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2021-889399
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-34454
---

# Interlib图书馆集群管理系统 showPhoto SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4HctxDEtGIfWS5yx50rrVLwqXS07J75OUefSCVpra8eCg-VikK0QysOkEAGF1T0XedO04vYiULmlT2XBN9Jfb2N1ri8XnYHd48Ziqfc9ryhMTHXfSSqgaQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Interlib
- **收录日期**：2025-04-08
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1909523964978053122
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-48952
- https://github.com/zan8in/wy876-POC/blob/main/%E5%B9%BF%E5%B7%9E%E5%9B%BE%E5%88%9B%E5%9B%BE%E4%B9%A6%E9%A6%86%E9%9B%86%E7%BE%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%B9%BF%E5%B7%9E%E5%9B%BE%E5%88%9B%E5%9B%BE%E4%B9%A6%E9%A6%86%E9%9B%86%E7%BE%A4%E7%B3%BB%E7%BB%9FWebBookNew%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2021-889399
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-34454
