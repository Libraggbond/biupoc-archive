---
title: 海康威视流媒体管理服务器 /config/user.xml 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: 海康威视
product: 海康威视流媒体管理服务器
published: '2021-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/87PF1fL-bsXdBPbRzGKDo_wgHvkOabNjHUjVohuzSSJaQzNyCOBhKoo6i5mMWalbrs2WbvIRD-VLTYdWeLKYImwFO2s2YvQWxUbUn2mgBAVdIoj1QUtlXWLDo5LNtAvhVKvy
references: []
---

# 海康威视流媒体管理服务器 /config/user.xml 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/87PF1fL-bsXdBPbRzGKDo_wgHvkOabNjHUjVohuzSSJaQzNyCOBhKoo6i5mMWalbrs2WbvIRD-VLTYdWeLKYImwFO2s2YvQWxUbUn2mgBAVdIoj1QUtlXWLDo5LNtAvhVKvy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：海康威视流媒体管理服务器
- **收录日期**：2021-07-07
- **PoC 状态**：Not yet public

## 描述

HIKVISION流媒体管理服务器存在未授权越权访问，造成敏感信息泄露。访问/config/user.xml可获得登录用户名和密码的Base64加密后的值。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
