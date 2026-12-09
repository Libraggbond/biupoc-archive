---
title: 东胜物流软件 /WorkFlow/WorkFlowGridSource.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: 东胜
product: 东胜物流软件
published: '2025-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X7jxLZvhbly4j7hbJcaO5T7u7PhA4r7CUKa6MDn9IxcuRJWWnSRwYnDb3avP7z6zYu5j6f6-2Rb5e5J0o6u1D0b46RV2VxzWG70A8-iv8saSjPgELt_KJAY
references:
- https://mrxn.net/jswz/dongsheng-WorkFlowGridSource-sqli.html
- https://www.wlaqsys.com/archives/12151
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://kk12-30.github.io/2025hvv/
- https://mrxn.net/jswz/page/16
---

# 东胜物流软件 /WorkFlow/WorkFlowGridSource.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X7jxLZvhbly4j7hbJcaO5T7u7PhA4r7CUKa6MDn9IxcuRJWWnSRwYnDb3avP7z6zYu5j6f6-2Rb5e5J0o6u1D0b46RV2VxzWG70A8-iv8saSjPgELt_KJAY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：东胜物流软件
- **收录日期**：2025-07-16
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是一款用于物流管理的企业级软件。该漏洞存在于WorkFlowGridSource.aspx页面的handle参数中，攻击者可以通过构造恶意的SQL语句，利用该漏洞获取数据库中的敏感信息，可能导致数据泄露、篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/dongsheng-WorkFlowGridSource-sqli.html
- https://www.wlaqsys.com/archives/12151
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://kk12-30.github.io/2025hvv/
- https://mrxn.net/jswz/page/16
