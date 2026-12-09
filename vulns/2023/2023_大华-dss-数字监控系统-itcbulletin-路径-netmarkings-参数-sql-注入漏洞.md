---
title: 大华 DSS 数字监控系统 itcBulletin 路径 netMarkings 参数 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 大华
product: 大华DSS数字监控系统
published: '2023-09-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/baZ3klFPNWqHPHtrqKqPnHYQHZlL033x7qgF4ZCgZNwX1g8vBsiOu_ES89qxvTgPRK0m7Y8OBq2vhz_K50DY9PIYOYHNvyl_nx-tOUqStTcGMTFgtGR-8kcRIaAhMNI5gzRz7rFFhxc2NENVqzC_
references:
- https://gobysec.net/updates#Dahua
---

# 大华 DSS 数字监控系统 itcBulletin 路径 netMarkings 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/baZ3klFPNWqHPHtrqKqPnHYQHZlL033x7qgF4ZCgZNwX1g8vBsiOu_ES89qxvTgPRK0m7Y8OBq2vhz_K50DY9PIYOYHNvyl_nx-tOUqStTcGMTFgtGR-8kcRIaAhMNI5gzRz7rFFhxc2NENVqzC_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：大华DSS数字监控系统
- **收录日期**：2023-09-28
- **PoC 状态**：Not yet public

## 描述

大华 DSS 数字监控系统是大华开发的一款安防视频监控系统，拥有实时监视、云台操作、录像回放、报警处理、设备管理等功能。攻击者可向 /portal/services/itcBulletin 路由发送特殊构造的数据包，利用报错注入获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Dahua
