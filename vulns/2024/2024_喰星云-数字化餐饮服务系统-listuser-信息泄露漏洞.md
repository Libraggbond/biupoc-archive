---
title: 喰星云·数字化餐饮服务系统 /listuser 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: ''
product: 数字化餐饮服务系统
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bYrel3unMDxa4JM7Y4LsRq2cq422VIehxxVaiTNRupekLkkoyAP2oiXtkwrcYgWD6vJ1oyRlu03Z500n3PtyzaNTujqWlSPVkcWIplLPPhgpAijchKyilFIdE4EExA
references: []
---

# 喰星云·数字化餐饮服务系统 /listuser 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bYrel3unMDxa4JM7Y4LsRq2cq422VIehxxVaiTNRupekLkkoyAP2oiXtkwrcYgWD6vJ1oyRlu03Z500n3PtyzaNTujqWlSPVkcWIplLPPhgpAijchKyilFIdE4EExA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：数字化餐饮服务系统
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

喰星云·数字化餐饮服务系统是一款专为餐饮企业设计的综合性管理软件，旨在通过信息化手段提升餐饮企业的运营效率、降低运营成本，并实现数据驱动的决策管理。该系统包括供应链管理、财务管理、巡店管理、人力资源管理等多个模块，可全面覆盖餐饮企业的日常运营需求。覆盖餐饮企业从采购、库存、销售到财务、人力资源等各个环节，实现一体化管理。喰星云·数字化餐饮服务系统 listuser 接口处存在信息泄露漏洞，未经身份验证的远程攻击者可利用此漏洞读取后台管理员账号密码登录凭证信息，导致后台权限被控，造成信息泄露，使系统处于极不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
