---
title: Oracle MySQL Cluster Data Node GSN_PROCESSINFO_REP 远程代码执行漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: oracle
product: Oracle
published: '2024-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AqX4KrQmKrTUkdhOHkfFtMxmPkTJfH4jh_VXp27-ooq7k30eyg4HDBcLSq4h3U5pNnX4gpReC1ZCxb01HJelniKZuALv6Gw5TLH76izFdThycSP_IDkouYQMOmqQHg06NrxzyCAz
references:
- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=720630
---

# Oracle MySQL Cluster Data Node GSN_PROCESSINFO_REP 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AqX4KrQmKrTUkdhOHkfFtMxmPkTJfH4jh_VXp27-ooq7k30eyg4HDBcLSq4h3U5pNnX4gpReC1ZCxb01HJelniKZuALv6Gw5TLH76izFdThycSP_IDkouYQMOmqQHg06NrxzyCAz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：Oracle
- **收录日期**：2024-03-07
- **PoC 状态**：Not yet public

## 描述

Oracle MySQL中存在远程代码执行漏洞。该漏洞是由于处理GSN_PROCESSINFO_REP信号时，MySQL NDB Cluster组件中存在错误导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=720630
