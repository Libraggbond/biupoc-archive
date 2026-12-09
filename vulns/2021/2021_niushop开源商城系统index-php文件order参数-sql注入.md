---
title: Niushop开源商城系统index.php文件order参数-SQL注入
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: SHOP++
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fmxiVyLbEnT5dcxLHQ-QKYqobPeMJ_GDL8MlU471lna3KBKz7deT776JcZ0AGu-hAGbp75QKIprHLHqWICLoLj8TntysdTgiFMg-jzgQE3wLQPULnvvUEg
references:
- https://www.ddpoc.com/DVB-2021-459.html
---

# Niushop开源商城系统index.php文件order参数-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fmxiVyLbEnT5dcxLHQ-QKYqobPeMJ_GDL8MlU471lna3KBKz7deT776JcZ0AGu-hAGbp75QKIprHLHqWICLoLj8TntysdTgiFMg-jzgQE3wLQPULnvvUEg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：SHOP++
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Niushop开源商城 【漏洞描述】NIUSHOP牛酷开源商城系统index.php文件中由于商品价格参数未充分过滤导致order参数存在SQL注入漏洞，攻击者可以利用该漏洞获取数据库账户和密码等信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-459.html
