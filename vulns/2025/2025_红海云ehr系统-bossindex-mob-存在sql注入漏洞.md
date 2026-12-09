---
title: 红海云eHR系统 BossIndex.mob 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 红海云
product: 红海云eHR
published: '2025-11-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Dh3Ai0qCYX2OQgKobw89qSq-eH-dNPvmV9hDwYHG7G7IjvvSvlCIIYZOMWN6hcoMnepijCR-dzwbyDdWleUgj3h2SCieukVVZHuGiFnEVJp7
references:
- https://mrxn.net/jswz/redseaplatform-BossIndex-sqli.html
- https://www.ddpoc.com/DVB-2025-10336.html
- https://www.gm7.org/archives/19502
- https://cn-sec.com/archives/4779312.html
- https://www.gm7.org/archives/17122
- https://cn-sec.com/archives/tag/bossindex-mob
---

# 红海云eHR系统 BossIndex.mob 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Dh3Ai0qCYX2OQgKobw89qSq-eH-dNPvmV9hDwYHG7G7IjvvSvlCIIYZOMWN6hcoMnepijCR-dzwbyDdWleUgj3h2SCieukVVZHuGiFnEVJp7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：红海云eHR
- **收录日期**：2025-11-13
- **PoC 状态**：Not yet public

## 描述

红海云eHR BossIndex.mob 接口存在SQL注入漏洞。恶意攻击者可以利用该漏洞执行恶意的注入语句，获取敏感数据或篡改数据库。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/redseaplatform-BossIndex-sqli.html
- https://www.ddpoc.com/DVB-2025-10336.html
- https://www.gm7.org/archives/19502
- https://cn-sec.com/archives/4779312.html
- https://www.gm7.org/archives/17122
- https://cn-sec.com/archives/tag/bossindex-mob
