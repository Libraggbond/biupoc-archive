---
title: 用友NCCloud /queryApplyTypes 接口存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2023-10-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TMp9aatIIzpSl3XBIp1XxjtW65YL_-Y53IlH5nt9Ju_E_oml0ACaMa49WrBvKcFW3DDsDDVy-b-r7h0WRV7_GI5I82zeMYaDig0nnQ1ybawC9OXbVw
references:
- https://github.com/for-A1kaid/CodeAudit/blob/main/Code_Audit/nccloud.md
- https://stack.chaitin.com/poc/detail/4010
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9FqueryPsnInfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443510
---

# 用友NCCloud /queryApplyTypes 接口存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TMp9aatIIzpSl3XBIp1XxjtW65YL_-Y53IlH5nt9Ju_E_oml0ACaMa49WrBvKcFW3DDsDDVy-b-r7h0WRV7_GI5I82zeMYaDig0nnQ1ybawC9OXbVw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2023-10-27
- **PoC 状态**：Not yet public

## 描述

用友nc-cloud /ncchr/busitrip/apply/queryApplyTypes sql注入，攻击者可以获取数据库信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/for-A1kaid/CodeAudit/blob/main/Code_Audit/nccloud.md
- https://stack.chaitin.com/poc/detail/4010
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9FqueryPsnInfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443510
