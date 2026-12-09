---
title: 大华 智慧园区综合管理平台 capture_handle.action 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 大华
product: 大华智慧园区综合管理平台
published: '2024-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2PHOAVLoqycIh2OX-a5EgO0bAuLhN0q9_Lmksr4S0ZRquWDyDtcneVlDBQ0ZagryKx40b0ud5W5R3mr8sJAzr4Oq1DBDEkcA5f1rd5u7jGkoKbbQ3IYXcOHUg2nXVS9nXBgXsu35D83D
references:
- https://gobysec.net/updates#Dahua
---

# 大华 智慧园区综合管理平台 capture_handle.action 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2PHOAVLoqycIh2OX-a5EgO0bAuLhN0q9_Lmksr4S0ZRquWDyDtcneVlDBQ0ZagryKx40b0ud5W5R3mr8sJAzr4Oq1DBDEkcA5f1rd5u7jGkoKbbQ3IYXcOHUg2nXVS9nXBgXsu35D83D) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：大华智慧园区综合管理平台
- **收录日期**：2024-07-10
- **PoC 状态**：Not yet public

## 描述

大华智慧园区系列综合管理平台是为一般公共建筑提供安全高效的管理，打造智慧园区综合管理平台，通过融合大华在安防领域的专业经验和智能化前沿技术，集成视频、门禁、报警、停车场、考勤、访客、可视对讲机、信息发布等业务子系统。大华 智慧园区综合管理平台 capture_handle.action存在命令执行漏洞。攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Dahua
