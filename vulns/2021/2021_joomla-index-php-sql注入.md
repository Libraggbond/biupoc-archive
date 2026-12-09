---
title: joomla /index.php-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: joomla
product: Joomla
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4GGza8xL1Gx5uezyV6jf8BYnd8YU92hxziUUegdY0ki9RBDZ4N4Q_9K32hQKyAUxAP2j
references:
- https://www.ddpoc.com/DVB-2021-1175.html
---

# joomla /index.php-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4GGza8xL1Gx5uezyV6jf8BYnd8YU92hxziUUegdY0ki9RBDZ4N4Q_9K32hQKyAUxAP2j) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Joomla
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Joomla 【涉及版本】3.2.2，3.2.1 【漏洞描述】该系统modules/mod_tags_similar/helper.php脚本内的ModTagssimilarHelper::getList()方法没有正确过滤用户提供的输入，导致SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1175.html
