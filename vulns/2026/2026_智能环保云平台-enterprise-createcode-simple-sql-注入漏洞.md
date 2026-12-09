---
title: 智能环保云平台 /Enterprise/CreateCode_Simple SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 智能环保云平台
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a4kubDTGSW39iGjm1FdliGZkn7TczAfoIkJk8DnDY9PqKJRkJO8EQ8jOt4md89EywWJNEENdIGMJ1zInvWWPo4a82uiYwEYz4xcBwELjJrp71D_FDW_hN29OOxrKfbo
references:
- https://mrxn.net/jswz/acreldny-GetEnterpriseInfoMapByDate-GetDates-sqli.html
- https://www.gm7.org/archives/20022
- https://www.ddpoc.com/DVB-2025-9528.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0etEnterpriseInfoY%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3503769.html
---

# 智能环保云平台 /Enterprise/CreateCode_Simple SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a4kubDTGSW39iGjm1FdliGZkn7TczAfoIkJk8DnDY9PqKJRkJO8EQ8jOt4md89EywWJNEENdIGMJ1zInvWWPo4a82uiYwEYz4xcBwELjJrp71D_FDW_hN29OOxrKfbo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：智能环保云平台
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

智能环保云平台是一款用于环境监测和管理的云平台系统。该平台的 /Enterprise/CreateCode_Simple 接口存在SQL注入漏洞，攻击者可通过构造特殊的SQL语句，利用extractvalue函数触发XPATH语法错误，从而获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/acreldny-GetEnterpriseInfoMapByDate-GetDates-sqli.html
- https://www.gm7.org/archives/20022
- https://www.ddpoc.com/DVB-2025-9528.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%AE%89%E7%A7%91%E7%91%9E/%E5%AE%89%E7%A7%91%E7%91%9E%E7%8E%AF%E4%BF%9D%E7%94%A8%E7%94%B5%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0etEnterpriseInfoY%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3503769.html
