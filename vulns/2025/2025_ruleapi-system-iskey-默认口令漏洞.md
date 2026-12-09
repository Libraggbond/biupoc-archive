---
title: RuleApi /system/isKey 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: RuleApi
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uH8f3IlDrrUZXPRNhe6DkaeCskIgmU4UO1qD-cZ7K4isFuNXvWC8sMeR1iHT5iyiyo4pJQg-gM1q0U_K9k0ntOiPWQ
references:
- https://www.cnblogs.com/apachecn/p/19269144
- https://nvd.nist.gov/vuln/detail/cve-2024-42173
- https://cwe.mitre.org/data/definitions/1393.html
- https://dev.to/guardingpearsoftware/why-default-passwords-are-still-a-massive-problem-in-2025-3gc4
- https://www.cisa.gov/news-events/bulletins/sb25-237
---

# RuleApi /system/isKey 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uH8f3IlDrrUZXPRNhe6DkaeCskIgmU4UO1qD-cZ7K4isFuNXvWC8sMeR1iHT5iyiyo4pJQg-gM1q0U_K9k0ntOiPWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：RuleApi
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

RuleApi是一款基于typecho正式版数据库，使用JAVA语言Springboot框架，整合redis缓存数据库，COS、OSS对象存储的API程序。RuleApi在V1.0.0&nbsp;bate及以后版本中存在管理中心默认key&nbsp;123456，攻击者可利用默认key登录管理后台修改系统设置，后台设置中存在Mysql、Redis用户密码，COS&nbsp;SecretKey等配置信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/apachecn/p/19269144
- https://nvd.nist.gov/vuln/detail/cve-2024-42173
- https://cwe.mitre.org/data/definitions/1393.html
- https://dev.to/guardingpearsoftware/why-default-passwords-are-still-a-massive-problem-in-2025-3gc4
- https://www.cisa.gov/news-events/bulletins/sb25-237
