---
title: 智互联WMS getsyspdaversionlistbyparams SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 智互联WMS
published: '2026-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9PdwMYA5QhOsH4SV6qmFZqt4a1GeD7snzjvCgLM4pWMGvDPZl2b3zDVriMsYKkQLibZQLSkwMR51X2TgLWijJCWkgWMT6XW3OJB2enqebAJyrSzHrQ
references:
- https://cn-sec.com/archives/5222410.html
- https://www.gm7.org/archives/98458
- https://cn-sec.com/archives/5200118.html
- https://www.gm7.org/archives/96709
- https://www.gm7.org/archives/93180
---

# 智互联WMS getsyspdaversionlistbyparams SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9PdwMYA5QhOsH4SV6qmFZqt4a1GeD7snzjvCgLM4pWMGvDPZl2b3zDVriMsYKkQLibZQLSkwMR51X2TgLWijJCWkgWMT6XW3OJB2enqebAJyrSzHrQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：智互联WMS
- **收录日期**：2026-05-15
- **PoC 状态**：Not yet public

## 描述

智互联WMS是一款面向仓储物流行业的智能化仓储管理系统，提供入库管理、出库管理、库存盘点、货位管理、波次策略等核心功能，广泛应用于制造业、电商物流、第三方仓储等行业场景。该系统基于Java开发，采用前后端分离架构，支持多仓库、多货主、多业态的复杂仓储业务。智互联WMS的 /dapilc/restful/service/ilcwmsplus/ISysPdaVersionService/getsyspdaversionlistbyparams 接口存在SQL注入漏洞，攻击者可通过JSON请求体中的condition.field参数构造恶意的SQL语句，利用floor(rand(0)*2)报错注入获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/5222410.html
- https://www.gm7.org/archives/98458
- https://cn-sec.com/archives/5200118.html
- https://www.gm7.org/archives/96709
- https://www.gm7.org/archives/93180
