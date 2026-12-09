---
title: 锐捷校园网自助服务系统 /operatorReportorRoamService SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 锐捷
product: 锐捷校园网自助服务系统
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bW18UtuBNTcysCvB_mXRdcwv6Y3NsBDZ3xWL8pOmaeOoRWcbOoHsss_KQbnFjfDM4Bz73B19ZxhCsF55-3XuycGZh0raSqzx0G1qe-eCftnXLY17JhQkXUtkK87l5c-4oiHGvU030ZZplQ
references: []
---

# 锐捷校园网自助服务系统 /operatorReportorRoamService SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bW18UtuBNTcysCvB_mXRdcwv6Y3NsBDZ3xWL8pOmaeOoRWcbOoHsss_KQbnFjfDM4Bz73B19ZxhCsF55-3XuycGZh0raSqzx0G1qe-eCftnXLY17JhQkXUtkK87l5c-4oiHGvU030ZZplQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：锐捷校园网自助服务系统
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

锐捷校园网自助服务系统是锐捷网络推出的一款面向学校和校园网络管理的解决方案。该系统旨在提供便捷的网络自助服务，使学生、教职员工和网络管理员能够更好地管理和利用校园网络资源。锐捷校园网自助服务系统 operatorReportorRoamService 接口存在SQL注入漏洞，未经身份验证的攻击者可以利用此漏洞获取数据库操作权限，进一步利用os-shell可实现远程命令执行，存在服务器被控的风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
