---
title: 深科特LEAN MES /Handler/EquipmentTree.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 深科特
product: 深科特LEAN MES
published: '2025-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Eq3Xw6SFu1NHBgmaWQMPOr9pC0x4romsKGezDTk4ljxGZkCBSl30guop35nzxT66EPMdvelOtXubN3D1Wjh5MU_I1R5CwDNUc_tv2CQRsb5xUysgbC4iO2I
references:
- https://mrxn.net/jswz/lean-mes-EquipmentTree-sqli.html
- https://www.ddpoc.com/DVB-2025-10279.html
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
---

# 深科特LEAN MES /Handler/EquipmentTree.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Eq3Xw6SFu1NHBgmaWQMPOr9pC0x4romsKGezDTk4ljxGZkCBSl30guop35nzxT66EPMdvelOtXubN3D1Wjh5MU_I1R5CwDNUc_tv2CQRsb5xUysgbC4iO2I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：深科特LEAN MES
- **收录日期**：2025-11-03
- **PoC 状态**：Not yet public

## 描述

深科特LEAN MES系统的/Handler/EquipmentTree.ashx接口存在SQL注入漏洞，攻击者通过构造恶意id参数注入SQL语句，会导致数据库出现类型转换异常，可进一步利用获取敏感信息或执行命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/lean-mes-EquipmentTree-sqli.html
- https://www.ddpoc.com/DVB-2025-10279.html
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
