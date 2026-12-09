---
title: 方正畅享全媒体新闻采编系统 screen.do存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 方正
product: 方正畅享全媒体新闻采编系统
published: '2024-12-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gkf6jN_iRlWn7mCSu48ZiVv82pAe7gds3LcUpDCnpKMpDD7C1pjqMmG7z0ZPoyECz1nAJpT9atiYQ4v5efyV13d7HO3ikvCPf0jgda_1fUbprW_GRlILHHHcQOUrmOV_0Q
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9Fscreen.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3644958.html
- https://github.com/Nriver/wy876-POC
- https://6cloudtech.com/portal/article/index/id/1471.html
- http://www.aqtd.com/nd.jsp?id=7624
- https://avd.aliyun.com/detail?id=AVD-2024-1770954
- https://www.tutusec.com/1060.html
---

# 方正畅享全媒体新闻采编系统 screen.do存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gkf6jN_iRlWn7mCSu48ZiVv82pAe7gds3LcUpDCnpKMpDD7C1pjqMmG7z0ZPoyECz1nAJpT9atiYQ4v5efyV13d7HO3ikvCPf0jgda_1fUbprW_GRlILHHHcQOUrmOV_0Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：方正畅享全媒体新闻采编系统
- **收录日期**：2024-12-18
- **PoC 状态**：Not yet public

## 描述

方正全媒体新闻采编系统是一个面向媒体深度融合的技术平台。它基于大数据和AI技术，集成了指挥中心、采集中心、编辑中心、发布中心、绩效考核中心、资料中心等多个功能。方正畅享全媒体新闻采编系统screen.do存在SQL漏洞，未经身份认证的攻击者可以利用此漏洞获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9Fscreen.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3644958.html
- https://github.com/Nriver/wy876-POC
- https://6cloudtech.com/portal/article/index/id/1471.html
- http://www.aqtd.com/nd.jsp?id=7624
- https://avd.aliyun.com/detail?id=AVD-2024-1770954
- https://www.tutusec.com/1060.html
