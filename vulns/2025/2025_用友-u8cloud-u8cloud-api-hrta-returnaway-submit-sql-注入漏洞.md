---
title: 用友 U8Cloud /u8cloud/api/hrta/returnaway/submit SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8Cloud
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nkK4pti7QFtMJMVadX4Rutv2b8BY98bxg8MF1Wtmm_h67kJQpjDdOrXZN_JVmCWJE6rntpSojlk7vzHRtBGhMzwRf7dJfvaVdXsTHPBSyaXRlHPrMujTqf5k
references:
- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://www.ihonker.com/thread-32826-1-1.html
- https://cn-sec.com/archives/2724440.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/plbplbp/loudong001/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 用友 U8Cloud /u8cloud/api/hrta/returnaway/submit SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nkK4pti7QFtMJMVadX4Rutv2b8BY98bxg8MF1Wtmm_h67kJQpjDdOrXZN_JVmCWJE6rntpSojlk7vzHRtBGhMzwRf7dJfvaVdXsTHPBSyaXRlHPrMujTqf5k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8Cloud
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud是一款企业管理软件，广泛应用于企业的财务、人力资源和供应链管理中。该漏洞存在于/u8cloud/api/hrta/returnaway/submit接口中，攻击者可以通过构造恶意的SQL语句，利用该漏洞执行任意SQL查询，可能导致敏感数据泄露、数据篡改或系统控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://www.ihonker.com/thread-32826-1-1.html
- https://cn-sec.com/archives/2724440.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/plbplbp/loudong001/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
