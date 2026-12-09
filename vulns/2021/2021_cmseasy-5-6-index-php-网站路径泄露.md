---
title: CmsEasy 5.6 index.php-网站路径泄露
cve: ''
severity: 中危
type: 路径泄露
vendor: ''
product: CmsEasy
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TL0HMKNPZmsGQ2x27fLvkrONpUzYRDK7Dl0QhtBAVAhX4HR7xcfNwUDtI_oa1FRqZjU5Oi6NL0pD1lxmJfA1GvzwMA
references:
- https://www.ddpoc.com/DVB-2021-147.html
---

# CmsEasy 5.6 index.php-网站路径泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TL0HMKNPZmsGQ2x27fLvkrONpUzYRDK7Dl0QhtBAVAhX4HR7xcfNwUDtI_oa1FRqZjU5Oi6NL0pD1lxmJfA1GvzwMA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径泄露
- **影响产品**：CmsEasy
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】CmsEasy 【涉及版本】CmsEasy 5.6 【漏洞描述】访问一个不存在的case，url里带入isdebug=1则可看到报错信息，其中包含网站路径

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-147.html
