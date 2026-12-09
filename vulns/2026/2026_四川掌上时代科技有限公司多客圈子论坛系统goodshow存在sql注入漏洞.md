---
title: 四川掌上时代科技有限公司多客圈子论坛系统goodShow存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 多客圈子论坛系统goodShow
published: '2026-03-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/j7JC-tHVtMhqwj8UaRdldN2ReR3VeYNseKENVkx1gqIcDdGIohqrP4ORxNHG76Q8PoAr-BHm0EYw9-bJyPUca-bh_ooFLw6tO9MPOeOBMIEFwahoEN-P4oHfy7mB6w2WfUkMFxRYtvOE80NcH6o1yORptUk
references:
- https://ddpoc.com/DVB-2026-10962.html
- https://ddpoc.com/DVB-2026-10961.html
- https://ddpoc.com/DVB-2025-10216.html
---

# 四川掌上时代科技有限公司多客圈子论坛系统goodShow存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/j7JC-tHVtMhqwj8UaRdldN2ReR3VeYNseKENVkx1gqIcDdGIohqrP4ORxNHG76Q8PoAr-BHm0EYw9-bJyPUca-bh_ooFLw6tO9MPOeOBMIEFwahoEN-P4oHfy7mB6w2WfUkMFxRYtvOE80NcH6o1yORptUk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：多客圈子论坛系统goodShow
- **收录日期**：2026-03-18
- **PoC 状态**：Not yet public

## 描述

该系统存在SQL报错注入漏洞，攻击者可通过构造特殊Payload触发数据库错误回显，利用报错信息直接获取数据库版本、表结构、字段名及敏感数据内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-10962.html
- https://ddpoc.com/DVB-2026-10961.html
- https://ddpoc.com/DVB-2025-10216.html
