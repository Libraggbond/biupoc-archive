---
title: 华天动力OA getRelationData 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 华天动力
product: 华天动力OA
published: '2025-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XobEu45cp3GRVh61U8dl0gGdttFPWREfyGF9eFK066lFHoGDth2cPw5IwZkK9KHQtqU_4_0GvaMn9PkiJN1upFOx7DYbMGn6Pd1CS2oxXQ
references:
- https://cn-sec.com/archives/4815681.html
- https://www.gm7.org/archives/20004
- https://www.ddpoc.com/DVB-2025-10562.html
- https://cn-sec.com/archives/4787008.html
- https://www.gm7.org/archives/17966
- https://cn-sec.com/archives/tag/getrelationdata
---

# 华天动力OA getRelationData 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XobEu45cp3GRVh61U8dl0gGdttFPWREfyGF9eFK066lFHoGDth2cPw5IwZkK9KHQtqU_4_0GvaMn9PkiJN1upFOx7DYbMGn6Pd1CS2oxXQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：华天动力OA
- **收录日期**：2025-12-31
- **PoC 状态**：Not yet public

## 描述

华天动力OA在getRelationData方法中存在sql注入，攻击者可通过未经授权的攻击者可通过时间盲注形式获取数据

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4815681.html
- https://www.gm7.org/archives/20004
- https://www.ddpoc.com/DVB-2025-10562.html
- https://cn-sec.com/archives/4787008.html
- https://www.gm7.org/archives/17966
- https://cn-sec.com/archives/tag/getrelationdata
