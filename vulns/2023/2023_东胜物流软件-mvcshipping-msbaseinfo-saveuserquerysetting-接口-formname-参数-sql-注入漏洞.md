---
title: 东胜物流软件 /MvcShipping/MsBaseInfo/SaveUserQuerySetting 接口 formname 参数 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2023-09-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fjSl1sFA7bKTSfWp0bG7NmRF7SVC0cowWPgMRBezXjBbDpCe7geMcIOS8ZtoL_SgvXDpM5STCUYnpbzSOEbiAmxwf1oieqL7Ghe8Y1baq54dTRYSXG3Ea6NWKQAUAfZb7WMpUl6oyvNSAh6GH8CaBeTCaSW3FvhD71GQcKxZbnQLng
references:
- https://gobysec.net/updates#Dongsheng
---

# 东胜物流软件 /MvcShipping/MsBaseInfo/SaveUserQuerySetting 接口 formname 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fjSl1sFA7bKTSfWp0bG7NmRF7SVC0cowWPgMRBezXjBbDpCe7geMcIOS8ZtoL_SgvXDpM5STCUYnpbzSOEbiAmxwf1oieqL7Ghe8Y1baq54dTRYSXG3Ea6NWKQAUAfZb7WMpUl6oyvNSAh6GH8CaBeTCaSW3FvhD71GQcKxZbnQLng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2023-09-07
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是一款集订单管理、仓库管理、运输管理等多种功能于一体的物流管理软件。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Dongsheng
