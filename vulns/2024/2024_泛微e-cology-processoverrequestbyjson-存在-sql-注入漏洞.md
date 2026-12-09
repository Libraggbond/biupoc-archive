---
title: 泛微e-cology ProcessOverRequestByJson 存在 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微ecology
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kmQ7Z2UCoIx8a1qjA2MXhuGn0DjXCt_fDZExdv8QEQVRaa7vWd30eN3ckQ6uImv9iQs1lv7fbhWZVrEavmWAKqDhlUZ3SK-DgKqP5PHrRlSUxGvuLNNh6S6a
references:
- https://www.ddpoc.com/DVB-2024-7651.html
---

# 泛微e-cology ProcessOverRequestByJson 存在 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kmQ7Z2UCoIx8a1qjA2MXhuGn0DjXCt_fDZExdv8QEQVRaa7vWd30eN3ckQ6uImv9iQs1lv7fbhWZVrEavmWAKqDhlUZ3SK-DgKqP5PHrRlSUxGvuLNNh6S6a) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微ecology
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

泛微e-cology是一款由泛微网络科技开发的协同管理平台，支持人力资源、财务、行政等多功能管理和移动办公。泛微e-cology 9.0QRcodeBuildAction 存在认证绕过导致 SQL 注入漏洞，攻击者可利用此漏洞获取数据库中敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7651.html
