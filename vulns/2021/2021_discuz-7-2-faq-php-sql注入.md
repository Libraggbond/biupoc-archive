---
title: Discuz! 7.2 faq.php-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Discuz!
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6NGzAfd_vYQH3wQ5lZD1rpY-3wz9BHBgolntqSAtMD_YJVsPVFlNJFr5zco95ykqne7mAZY
references:
- https://www.ddpoc.com/DVB-2021-913.html
---

# Discuz! 7.2 faq.php-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6NGzAfd_vYQH3wQ5lZD1rpY-3wz9BHBgolntqSAtMD_YJVsPVFlNJFr5zco95ykqne7mAZY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Discuz!
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Discuz! 【涉及版本】7.2 【漏洞描述】 在faq.php中使用的gids变量未被初始化，导致sql注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-913.html
