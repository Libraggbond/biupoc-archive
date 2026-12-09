---
title: 深科特 LEAN MES 系统 /Handler/ChooseLineAndRes.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 深科特
product: 深科特LEAN MES系统
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6LEklFYtU4mVXvDwGHooh2aBBy2zhTJHRRSRweNZ0CSscx3rHIxw_LfLaOS9ePcrSL8wvlfVOww6NWTUu8Et_oJ_1OGURcmEkw7fz630D96Y1v9focCRawikxHA0dMzo_zkgAA
references:
- https://mrxn.net/jswz/lean-mes-ChooseLineAndRes-sqli.html
- https://cn-sec.com/archives/5121578.html
- https://www.gm7.org/archives/57869
- https://ddpoc.com/DVB-2026-10998.html
- https://zone.ci/secarticles/wx/513056.html
- https://cn-sec.com/archives/tag/chooselineandres
---

# 深科特 LEAN MES 系统 /Handler/ChooseLineAndRes.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6LEklFYtU4mVXvDwGHooh2aBBy2zhTJHRRSRweNZ0CSscx3rHIxw_LfLaOS9ePcrSL8wvlfVOww6NWTUu8Et_oJ_1OGURcmEkw7fz630D96Y1v9focCRawikxHA0dMzo_zkgAA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：深科特LEAN MES系统
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

深科特 LEAN MES 系统是一款用于制造执行系统的管理软件。该漏洞存在于 /Handler/ChooseLineAndRes.ashx 接口中，攻击者可以通过构造恶意的 SQL 语句，利用该漏洞获取数据库中的敏感信息，甚至可能进一步控制系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/lean-mes-ChooseLineAndRes-sqli.html
- https://cn-sec.com/archives/5121578.html
- https://www.gm7.org/archives/57869
- https://ddpoc.com/DVB-2026-10998.html
- https://zone.ci/secarticles/wx/513056.html
- https://cn-sec.com/archives/tag/chooselineandres
