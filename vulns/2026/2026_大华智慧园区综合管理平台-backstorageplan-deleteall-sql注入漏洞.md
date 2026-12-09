---
title: 大华智慧园区综合管理平台 backStoragePlan_deleteAll SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 大华
product: 大华智慧园区综合管理平台
published: '2026-08-20 11:15:10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g47o9pLGgaEqwGY8PBvvz24Mb1DcdxPv_Ed_LnQJgE_PLKplOwUWBs419kZ7JIUX6O5OD2ke8N6fk-tcbBfM_d3_GLUvwpKemJYiHK5P6Nc62Bk1s6e8MCrhutCmbNe1uAPLVJJWtS0V
references:
- https://stack.chaitin.com/vuldb/detail/79f5deda-547c-4231-b413-285548d5fd04
---

# 大华智慧园区综合管理平台 backStoragePlan_deleteAll SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g47o9pLGgaEqwGY8PBvvz24Mb1DcdxPv_Ed_LnQJgE_PLKplOwUWBs419kZ7JIUX6O5OD2ke8N6fk-tcbBfM_d3_GLUvwpKemJYiHK5P6Nc62Bk1s6e8MCrhutCmbNe1uAPLVJJWtS0V) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：大华智慧园区综合管理平台
- **收录日期**：2026-08-20 11:15:10
- **PoC 状态**：Not yet public

## 描述

大华智慧园区综合管理平台 backStoragePlan_deleteAll 接口存在SQL注入漏洞。该接口未对用户输入的参数进行充分过滤与参数化处理，攻击者可通过构造恶意SQL语句，利用该接口实现数据库的越权查询、数据篡改甚至拖库，进而获取系统敏感信息或控制数据库服务，对业务数据安全构成严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/79f5deda-547c-4231-b413-285548d5fd04
