---
title: 泛微OA e-cology SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-8H8B90y5tY9HczkB6jkJQNEzkoIL_qMAr75y8_TuuUieTEVw4AFF524V9PVGIbR5aGWBPVFk_4fda9o
references:
- https://www.ddpoc.com/DVB-2021-2138.html
---

# 泛微OA e-cology SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-8H8B90y5tY9HczkB6jkJQNEzkoIL_qMAr75y8_TuuUieTEVw4AFF524V9PVGIbR5aGWBPVFk_4fda9o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

泛微提供了移动办公、微信办公、协同办公(OA)、流程管理、信息门户、知识管理、费控管理等功能，适用于手机和pc端，是当今比较主流的OA系统之一。泛微OA系统的WorkflowCenterTreeData接口在收到用户输入的时候未进行安全过滤，oracle数据库传入恶意SQL语句，导致SQL漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2138.html
