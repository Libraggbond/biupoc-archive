---
title: 铭飞CMS /cms/content/list.do 接口 sqlWhere 参数 SQL 注入漏洞（CNVD-2024-06148）
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 铭飞CMS
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U7v0bL5VsXR0qo49iw6ayUqCxqA5vsAwKfYSsXxqKOmMLUfYbn-NMalfh23K4CBmZOM1MmORnvQNzsxtN7EtETcl13VzXKQ0IsodnHNjdKbMXhXdjFwrkou9Bo_JY7FRUVQJSmcsL9vDigtR8tYKd5Aqm2H4dA
references:
- https://gobysec.net/updates#Mingfei
---

# 铭飞CMS /cms/content/list.do 接口 sqlWhere 参数 SQL 注入漏洞（CNVD-2024-06148）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U7v0bL5VsXR0qo49iw6ayUqCxqA5vsAwKfYSsXxqKOmMLUfYbn-NMalfh23K4CBmZOM1MmORnvQNzsxtN7EtETcl13VzXKQ0IsodnHNjdKbMXhXdjFwrkou9Bo_JY7FRUVQJSmcsL9vDigtR8tYKd5Aqm2H4dA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：铭飞CMS
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

铭飞CMS是一款基于java开发的一套轻量级开源内容管理系统,铭飞CMS简洁、安全、开源、免费,可运行在Linux、Windows、MacOSX、Solaris等各种平台上,专注为公司企业、个人站长快速建站提供解决方案。铭飞CMS&nbsp;/cms/content/list.do&nbsp;接口存在&nbsp;sql&nbsp;注入漏洞，能够利用该漏洞获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Mingfei
