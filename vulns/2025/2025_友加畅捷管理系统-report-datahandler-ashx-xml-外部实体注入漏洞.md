---
title: 友加畅捷管理系统 Report/DataHandler.ashx XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 友加畅捷
product: 友加畅捷管理系统
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/p8eGFQham_yhhEarnJdVpZc-lKEyCSfEJ5e5FLUH_fdqh3g8vhbPk7vD-id9tDmpuFpno1yyZ6rjoOZZ1P_dQojXeKGqDbOxglltsVRSwwJH05XdiwoYV_Qxv0VJPR8kYD6PXGGf61c
references:
- https://mrxn.net/jswz/youjiasoft-Report-DataHandler-xxe.html
- https://www.gm7.org/archives/13768
- https://ddpoc.com/DVB-2025-10413.html
- https://cn-sec.com/archives/4766111.html
- https://www.gm7.org/archives/15470
- https://cn-sec.com/archives/4788803.html
---

# 友加畅捷管理系统 Report/DataHandler.ashx XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p8eGFQham_yhhEarnJdVpZc-lKEyCSfEJ5e5FLUH_fdqh3g8vhbPk7vD-id9tDmpuFpno1yyZ6rjoOZZ1P_dQojXeKGqDbOxglltsVRSwwJH05XdiwoYV_Qxv0VJPR8kYD6PXGGf61c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：友加畅捷管理系统
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

友加畅捷管理系统是一款专为企业设计的管理软件，提供多种功能模块以满足企业管理需求。系统的 /Report/DataHandler.ashx 接口存在 XML 外部实体注入漏洞，攻击者可以通过构造恶意的 XML 数据包，利用该漏洞读取服务器上的敏感文件或执行其他恶意操作，导致信息泄露或系统安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/youjiasoft-Report-DataHandler-xxe.html
- https://www.gm7.org/archives/13768
- https://ddpoc.com/DVB-2025-10413.html
- https://cn-sec.com/archives/4766111.html
- https://www.gm7.org/archives/15470
- https://cn-sec.com/archives/4788803.html
