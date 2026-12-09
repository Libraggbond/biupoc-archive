---
title: ownCloud Server 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: ownCloud Server
published: '2017-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b_TNCjvdLMVQ6aIknWceG5rPw4h3KkQnAn3lgEx8ObT8hc31KegffusSjoQBEF_05mqNXq6GNmH2tvf-yg
references: []
---

# ownCloud Server 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b_TNCjvdLMVQ6aIknWceG5rPw4h3KkQnAn3lgEx8ObT8hc31KegffusSjoQBEF_05mqNXq6GNmH2tvf-yg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：ownCloud Server
- **收录日期**：2017-07-18
- **PoC 状态**：Not yet public

## 描述

ownCloud是德国ownCloud公司的一套免费且开源的个人云存储解决方案，它提供文件管理、音乐存储、日历等功能。ownCloud server是一个服务器版。 ownCloud Server中的错误页面存在跨站脚本漏洞。远程攻击者可通过向‘url’参数注入代码利用该漏洞在浏览器中执行任意的脚本代码。以下版本受到影响：ownCloud Server 8.2.12之前的版本，9.0.10之前的9.0.x版本，9.1.6之前的9.1.x版本，10.0.2之前的10.0.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
