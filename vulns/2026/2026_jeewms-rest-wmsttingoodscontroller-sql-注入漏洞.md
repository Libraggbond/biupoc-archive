---
title: JeeWMS /rest/wmSttInGoodsController SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: jeewms
product: Jee WMS
published: '2026-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/96VEO-mj6gTxtLYs5Pd7ur_P5Q04MG3ql6HUpLhjKjBNCuipKsbh0IkDI4HFHMEs8uZnbJY3-fBl7Wg9KZxZ1LSsEK4aOQFynZIDqG0
references:
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTVK
- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/JeeWMS-commonController-upload-rce.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/IC5FNV
- https://github.com/wy876/cve/issues/7
- https://mrxn.net/jswz/JeeWMS-iconController-upload-rce.html
---

# JeeWMS /rest/wmSttInGoodsController SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/96VEO-mj6gTxtLYs5Pd7ur_P5Q04MG3ql6HUpLhjKjBNCuipKsbh0IkDI4HFHMEs8uZnbJY3-fBl7Wg9KZxZ1LSsEK4aOQFynZIDqG0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Jee WMS
- **收录日期**：2026-04-30
- **PoC 状态**：Not yet public

## 描述

JeeWMS（Java企业级仓储管理系统）是一款基于Java技术开发的仓储管理软件，提供采购入库、销售出库、库存管理、调拨盘点、条码管理等核心功能，广泛应用于制造业、物流业、电商等行业的仓储管理场景。该系统支持多仓库、多货主、多业态的复杂仓储业务，提供灵活的配置和强大的报表分析功能。JeeWMS的 /rest/wmSttInGoodsController 接口存在SQL注入漏洞，攻击者可通过searchstr参数构造恶意的SQL语句，利用UPDATEXML函数进行基于错误的SQL注入，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTVK
- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/JeeWMS-commonController-upload-rce.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/IC5FNV
- https://github.com/wy876/cve/issues/7
- https://mrxn.net/jswz/JeeWMS-iconController-upload-rce.html
