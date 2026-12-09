---
title: 汉王e脸通综合管理平台 /manage/authMultiplePeople/queryManyPeopleGroupList.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NYVzQHnCl6zTFNi1h8X3CaUqlO80DtGyU2Qt1u5zP0gWGUrDQKVANOWQdtCUMRea4H41z57oBYeebRl8pgEX1fer85E0GbJQtVZWrhTRS7IwbtJCc5G53AX7Leyp-b3aHJ8mM9tMAgFnizQICPCbExhZzAXV1rlKtqWwQI4
references:
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4229944.html
- https://mrxn.net/jswz/hanvon-efacego-queryManyPeopleGroupList-sqli.html
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/33
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
---

# 汉王e脸通综合管理平台 /manage/authMultiplePeople/queryManyPeopleGroupList.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NYVzQHnCl6zTFNi1h8X3CaUqlO80DtGyU2Qt1u5zP0gWGUrDQKVANOWQdtCUMRea4H41z57oBYeebRl8pgEX1fer85E0GbJQtVZWrhTRS7IwbtJCc5G53AX7Leyp-b3aHJ8mM9tMAgFnizQICPCbExhZzAXV1rlKtqWwQI4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-07
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是一款用于智慧园区管理的综合性平台，提供门禁管理、人员管理等功能。该平台的 /manage/authMultiplePeople/queryManyPeopleGroupList.do 接口存在SQL注入漏洞，攻击者可以通过构造恶意SQL语句注入参数order，导致数据库信息泄露或进一步利用。该漏洞可能影响使用该平台的门禁管理系统，尤其是部署在关键场景中的系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4229944.html
- https://mrxn.net/jswz/hanvon-efacego-queryManyPeopleGroupList-sqli.html
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/33
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
