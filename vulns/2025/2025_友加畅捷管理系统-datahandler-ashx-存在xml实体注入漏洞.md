---
title: 友加畅捷管理系统 DataHandler.ashx 存在XML实体注入漏洞
cve: ''
severity: 中危
type: XML注入
vendor: 友加畅捷
product: 友加畅捷管理系统
published: '2025-12-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r7apgrc1gF0u77wHCuS332GYSi1_h9HNaqZAWJpheZqyW_9QMPYh5IrVgV5JLRqDbltW-5ucoUSVwvERbFggcKuC5hDwj8hl5m3LkuasJDmJtlnBuNW9xzyK0WZmkShG
references:
- https://mrxn.net/jswz/youjiasoft-Report-DataHandler-xxe.html
- https://ddpoc.com/DVB-2025-10413.html
- https://www.gm7.org/archives/13768
- https://cn-sec.com/archives/4766111.html
- https://mrxn.net/tag/XXE
- https://www.gm7.org/archives/15470
- https://bdziyi.com/61493/
---

# 友加畅捷管理系统 DataHandler.ashx 存在XML实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r7apgrc1gF0u77wHCuS332GYSi1_h9HNaqZAWJpheZqyW_9QMPYh5IrVgV5JLRqDbltW-5ucoUSVwvERbFggcKuC5hDwj8hl5m3LkuasJDmJtlnBuNW9xzyK0WZmkShG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XML注入
- **影响产品**：友加畅捷管理系统
- **收录日期**：2025-12-04
- **PoC 状态**：Not yet public

## 描述

友加畅捷管理系统 DataHandler.ashx存在XML实体注入漏洞，是由于其在处理XML输入时，未能有效禁用外部实体加载所导致。攻击者可以通过构造恶意的XML数据，并在其中引用外部实体，当系统解析这些未经严格过滤的XML数据时，便会触发漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/youjiasoft-Report-DataHandler-xxe.html
- https://ddpoc.com/DVB-2025-10413.html
- https://www.gm7.org/archives/13768
- https://cn-sec.com/archives/4766111.html
- https://mrxn.net/tag/XXE
- https://www.gm7.org/archives/15470
- https://bdziyi.com/61493/
