---
title: NiuShop开源商城 /index.php SQL 注入漏洞（CNVD-2017-08412）
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: ''
product: NiuShop
published: '2025-09-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DoNr4K0WwkvN_21RDc8f8kysekMDr6P3d6obGixMcsWqNye26TSHqKFcjHpaGEyXnh9TbHVI4IlAffU3G94DaemIZWBiuI53UCVbmYQBVztjlvpLte_yj0uFOYkB9KE
references:
- https://avd.aliyun.com/detail?id=AVD-2021-910332
- https://app.opencve.io/cve/?vendor=niushop
---

# NiuShop开源商城 /index.php SQL 注入漏洞（CNVD-2017-08412）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DoNr4K0WwkvN_21RDc8f8kysekMDr6P3d6obGixMcsWqNye26TSHqKFcjHpaGEyXnh9TbHVI4IlAffU3G94DaemIZWBiuI53UCVbmYQBVztjlvpLte_yj0uFOYkB9KE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：NiuShop
- **收录日期**：2025-09-19
- **PoC 状态**：Not yet public

## 描述

在 /index.php?s=/wap/goods/getShareContents///接口中，参数goods_id 未经过安全处理被直接用于构造 SQL 查询。攻击者可通过构造带有 SLEEP()的子查询让数据库延时，从而确认注入存在并进行盲注枚举。该问题属于盲注类 SQL 注入，可被用于长期数据抽取、探测数据库版本或制造拒绝服务（连接被长期占用）

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2021-910332
- https://app.opencve.io/cve/?vendor=niushop
