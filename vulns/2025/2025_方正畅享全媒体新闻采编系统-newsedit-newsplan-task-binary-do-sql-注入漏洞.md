---
title: 方正畅享全媒体新闻采编系统 /newsedit/newsplan/task/binary.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱2025,盲注
vendor: 方正
product: 方正畅享全媒体新闻采编系统
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CHo8fLu9TLHYn0SOUkEDn2aoX0jJZYM4T58YT_OW84xkbT5JCH47NigHoAXJywKycedDssfYvswAAi5B6o9j0h9f48kRHgbfa_1P4RXzOIGxC7WNp9vaqlMGvVSaqysFg58Y8EIMvE0rZxr5joPB8Svp8Aud
references:
- https://github.com/adminlove520/pocWiki/blob/main/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9Fbinary.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2828119.html
- http://www.aqtd.com/nd.jsp?id=7624
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08014
- https://avd.aliyun.com/detail?id=AVD-2025-1793283
---

# 方正畅享全媒体新闻采编系统 /newsedit/newsplan/task/binary.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CHo8fLu9TLHYn0SOUkEDn2aoX0jJZYM4T58YT_OW84xkbT5JCH47NigHoAXJywKycedDssfYvswAAi5B6o9j0h9f48kRHgbfa_1P4RXzOIGxC7WNp9vaqlMGvVSaqysFg58Y8EIMvE0rZxr5joPB8Svp8Aud) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：方正畅享全媒体新闻采编系统
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

方正畅享全媒体新闻采编系统是一款面向媒体行业的新闻采编管理平台，提供从新闻采集、编辑到发布的全流程管理功能。系统的 /newsedit/newsplan/task/binary.do 接口存在 SQL 注入漏洞，攻击者可以通过构造恶意的 SQL 语句，未经授权访问或篡改数据库中的敏感数据，从而对系统的完整性和安全性造成威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adminlove520/pocWiki/blob/main/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9Fbinary.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2828119.html
- http://www.aqtd.com/nd.jsp?id=7624
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08014
- https://avd.aliyun.com/detail?id=AVD-2025-1793283
