---
title: 美特CRM /druid/websession.html 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问,HW-2025
vendor: 美特
product: 美特CRM
published: '2025-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hXPvqC2Je0f3w4Kdz3MYgzglcy9BDJZjtRheOWhGngjl3PWvufl7Qx3QqQI2_TWY4fEsWCOOeavV4pzrz3hQOtoFzsc-dFZ6TaDw1iygc8Jg
references:
- https://mrxn.net/jswz/metasoft-getFile-rce-fileread.html
- https://nosec.org/m/share/5890.html
- https://cn-sec.com/archives/4229983.html
- https://www.gm7.org/archives/4453
- https://github.com/kk12-30/2025hvv
---

# 美特CRM /druid/websession.html 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hXPvqC2Je0f3w4Kdz3MYgzglcy9BDJZjtRheOWhGngjl3PWvufl7Qx3QqQI2_TWY4fEsWCOOeavV4pzrz3hQOtoFzsc-dFZ6TaDw1iygc8Jg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问,HW-2025
- **影响产品**：美特CRM
- **收录日期**：2025-07-07
- **PoC 状态**：Not yet public

## 描述

美特CRM 是一款客户关系管理系统。该漏洞存在于 /druid/websession.html 路径中，攻击者可以通过未授权访问该路径，获取敏感信息或进行权限提升操作。该漏洞可能导致企业关键业务数据泄露，影响范围广泛。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/metasoft-getFile-rce-fileread.html
- https://nosec.org/m/share/5890.html
- https://cn-sec.com/archives/4229983.html
- https://www.gm7.org/archives/4453
- https://github.com/kk12-30/2025hvv
