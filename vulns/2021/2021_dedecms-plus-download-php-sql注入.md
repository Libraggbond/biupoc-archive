---
title: dedecms plus/download.php-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: dedecms
product: DedeCMS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/J7RlOuKI46Gn6_o7QG5YJmW-TC-Bls2tN90zQmh2oZfCzmzbC1Le6aOguF9CD2ctCdz_Gp8qp_CLIkQ
references:
- https://www.ddpoc.com/DVB-2021-891.html
---

# dedecms plus/download.php-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J7RlOuKI46Gn6_o7QG5YJmW-TC-Bls2tN90zQmh2oZfCzmzbC1Le6aOguF9CD2ctCdz_Gp8qp_CLIkQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：DedeCMS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】DedeCMS 【涉及版本】5.7 【漏洞描述】dedecms全局变量$GLOBALS可以被任意修改，并且函数ExecuteNoneQuery2无过滤导致SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-891.html
