---
title: 深科特 LEAN MES系统 ChooseLineAndRes.ashx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 深科特
product: 深科特LEAN MES系统
published: '2026-03-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ofNgFSx8RMSVQQ9Omntsus2VcVGbAl3gga57W0NII_YLDAVyCsSwjhWsAF_B2DEt5IMAWfmHb0a0Lxo_X6_sqcalF5xJrbuK8lNjs0R8uYJzN_rzBG085cw
references:
- https://mrxn.net/jswz/lean-mes-ChooseLineAndRes-sqli.html
- https://www.gm7.org/archives/57869
- https://ddpoc.com/DVB-2026-10998.html
- https://zone.ci/secarticles/wx/513056.html
- https://cn-sec.com/archives/tag/chooselineandres
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://mrxn.net/tag/SQL%E6%B3%A8%E5%85%A5
---

# 深科特 LEAN MES系统 ChooseLineAndRes.ashx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ofNgFSx8RMSVQQ9Omntsus2VcVGbAl3gga57W0NII_YLDAVyCsSwjhWsAF_B2DEt5IMAWfmHb0a0Lxo_X6_sqcalF5xJrbuK8lNjs0R8uYJzN_rzBG085cw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：深科特LEAN MES系统
- **收录日期**：2026-03-23
- **PoC 状态**：Not yet public

## 描述

该系统/Handler/ChooseLineAndRes.ashx接口存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，获取数据库中的敏感信息或对数据库进行未授权操作，可能导致数据泄露、篡改或系统崩溃。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/lean-mes-ChooseLineAndRes-sqli.html
- https://www.gm7.org/archives/57869
- https://ddpoc.com/DVB-2026-10998.html
- https://zone.ci/secarticles/wx/513056.html
- https://cn-sec.com/archives/tag/chooselineandres
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://mrxn.net/tag/SQL%E6%B3%A8%E5%85%A5
