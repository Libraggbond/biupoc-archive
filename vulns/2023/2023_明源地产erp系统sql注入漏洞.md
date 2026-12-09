---
title: 明源地产ERP系统SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 明源云
product: 明源地产ERP
published: '2023-10-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YfqzXzfmC_QrQoBXOlZsF0rIBKim7V4TaYAtU9gRT7Zkv64PrdEW8M7ELsGjlAjAPy9W0agfIKiLNqL_LsNM
references:
- https://www.ddpoc.com/DVB-2023-5280.html
---

# 明源地产ERP系统SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YfqzXzfmC_QrQoBXOlZsF0rIBKim7V4TaYAtU9gRT7Zkv64PrdEW8M7ELsGjlAjAPy9W0agfIKiLNqL_LsNM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：明源地产ERP
- **收录日期**：2023-10-17
- **PoC 状态**：Not yet public

## 描述

明源地产ERP系统是一款集房源、客源、销售、财务、人力资源等功能于一身的综合性信息管理平台，旨在打通房地产企业各个部门之间的信息壁垒，实现资源优化配置，提高企业运营效率。该系统依托先进的技术支持，为用户提供简单、便捷的操作界面，满足房地产企业在销售、财务、人力等多个环节的精细化管理需求。房产erp系统对客服端ip权限校验时未对X-Forwarded-For获取ip进行过滤，导致存在sql注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5280.html
