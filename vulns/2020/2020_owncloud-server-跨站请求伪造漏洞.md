---
title: ownCloud Server 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: ''
product: ownCloud Server
published: '2020-01-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fmXfktVV-6cSGN5uCEHZYIIrW8461a_ME9_jX-lCrcYCXwNNgK0RYeqeT5BS_CIBBqSnBW2jIBKJFSn8Uu3vjXHf9Q
references: []
---

# ownCloud Server 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fmXfktVV-6cSGN5uCEHZYIIrW8461a_ME9_jX-lCrcYCXwNNgK0RYeqeT5BS_CIBBqSnBW2jIBKJFSn8Uu3vjXHf9Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：ownCloud Server
- **收录日期**：2020-01-24
- **PoC 状态**：Not yet public

## 描述

ownCloud是美国ownCloud公司的一套个人云存储解决方案。 ownCloud Server 5.0.15之前版本和6.0.2之前的6.0.x版本中存在跨站请求伪造漏洞，该漏洞源于程序没有正确验证用户输入。远程攻击者可借助特制HTTP请求利用该漏洞重置密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
