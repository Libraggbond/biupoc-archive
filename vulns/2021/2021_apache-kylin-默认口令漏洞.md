---
title: Apache Kylin 默认口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: apache
product: Apache Kylin
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bIaBb3acj5dpNzsI0810bcxQ-irzz2SUCZait9ZBnbokoNqvRkOmz0e6sRgCc0I6V3p8rb6RtUvHzg
references:
- https://www.ddpoc.com/DVB-2021-2246.html
---

# Apache Kylin 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bIaBb3acj5dpNzsI0810bcxQ-irzz2SUCZait9ZBnbokoNqvRkOmz0e6sRgCc0I6V3p8rb6RtUvHzg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Apache Kylin
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】apache kylin 【涉及版本】apache kylin【漏洞描述】kylin是目前大数据领域应用非常广泛的开源分布式的分析型数据仓库，能够提供提供Hadoop/Spark 之上的 SQL查询接口及多维分析（OLAP）能力该 WEB 系统在安装完成后会有一个默认管理员账号 admin，并且会设置固定的默认密码“KYLIN”，如果管理员没有特意修改，则黑客可以直接登陆获取大量敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2246.html
