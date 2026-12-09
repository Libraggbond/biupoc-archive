---
title: Apache solr-未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: apache
product: Apache Solr
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CrKxYRh-vKPBWn-Bz1znKK3owayPe2cDpV0u2dqRVcI4O5Ucn0Cj5LPBhzOhcTRNTeBn5A
references:
- https://www.ddpoc.com/DVB-2021-69.html
---

# Apache solr-未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CrKxYRh-vKPBWn-Bz1znKK3owayPe2cDpV0u2dqRVcI4O5Ucn0Cj5LPBhzOhcTRNTeBn5A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Apache Solr
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Apache solr 【漏洞描述】 Apachesolr的管理界面通常包含如下信息：solr的配置信息（包括路径，用户名，系统版本信息），数据库的配置信息（地址，用户名，密码），数据库搜索数据等。solr未授权访问的危害很大，可查询所有数据库信息，并读取系统任意文件，甚至getshell.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-69.html
