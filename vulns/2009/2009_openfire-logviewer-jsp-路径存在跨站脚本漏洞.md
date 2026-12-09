---
title: Openfire /logviewer.jsp 路径存在跨站脚本漏洞
cve: ''
severity: 低危
type: XSS
vendor: igniterealtime
product: Openfire
published: '2009-02-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ncEpLmrtxMJNFIyfX8980fVaKUcNdu2HKlcvhYLbJ63oew-Eahqf92sg53X5CeLTNLmIfIfr3JHblDT8WRjVtrchDYubjsnvDUl0JvP-fyH4
references: []
---

# Openfire /logviewer.jsp 路径存在跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ncEpLmrtxMJNFIyfX8980fVaKUcNdu2HKlcvhYLbJ63oew-Eahqf92sg53X5CeLTNLmIfIfr3JHblDT8WRjVtrchDYubjsnvDUl0JvP-fyH4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Openfire
- **收录日期**：2009-02-10
- **PoC 状态**：Not yet public

## 描述

Openfire是一款开放源码的实时协同程序。 Ignite Realtime Openfire 3.6.2版本存在多个跨站脚本攻击漏洞。远程攻击者可以借助到(a)logviewer.jsp和(b)log.jsp的(1)log参数；到(c)group-summary.jsp的(2)搜索参数；到(d)user-properties.jsp的(3)用户名参数；到(e)audit-policy.jsp的(4)logDir,(5)maxTotalSize,(6)maxFileSize, (7)maxDays和(8)logTimeout参数；到(f)server-properties.jsp的(9)propName参数以及到(g)muc-room-edit-form.jsp的(10)roomconfig_roomname和(11)roomconfig_roomdesc参数。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
