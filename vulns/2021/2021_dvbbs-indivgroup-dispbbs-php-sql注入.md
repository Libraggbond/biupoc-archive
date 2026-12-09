---
title: dvbbs indivgroup_dispbbs.php-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: dvbbs
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eIROrjrFokSwO6r05Dg3zvNiJm7GEPmwlj1os9FiTp-9rvxPfT4tj-yq6n1GlodZfN_ojgDp51nw-IiDNQ
references:
- https://www.ddpoc.com/DVB-2021-930.html
---

# dvbbs indivgroup_dispbbs.php-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eIROrjrFokSwO6r05Dg3zvNiJm7GEPmwlj1os9FiTp-9rvxPfT4tj-yq6n1GlodZfN_ojgDp51nw-IiDNQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：dvbbs
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Dvbbs 【涉及版本】2.0 【漏洞描述】动网（DVBBS）论坛系统是一个采用PHP和MYSQL的数据架构的高性能网站论坛解决方案；变量$groupboardid没有经过过滤放入sql语句中导致的注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-930.html
