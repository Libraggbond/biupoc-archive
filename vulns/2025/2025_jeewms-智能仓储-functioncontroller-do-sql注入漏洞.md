---
title: JeeWMS-智能仓储 functionController.do SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: jeewms
product: JeeWMS
published: '2025-07-23 10:08:37'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CxcygGNu8nxM6ACCds8UPecRZj7HPGScOG05DjRzBhZMqlt53f4VjMJb9w33RtSDaJWpxb_K_CfaYIaWtidThDE_Ym52PAh052QGcUcGctAD7nTN
references:
- https://nosec.org/m/share/5901.html
- https://www.tutusec.com/2273.html
- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFKA8
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
---

# JeeWMS-智能仓储 functionController.do SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CxcygGNu8nxM6ACCds8UPecRZj7HPGScOG05DjRzBhZMqlt53f4VjMJb9w33RtSDaJWpxb_K_CfaYIaWtidThDE_Ym52PAh052QGcUcGctAD7nTN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：JeeWMS
- **收录日期**：2025-07-23 10:08:37
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5901.html
- https://www.tutusec.com/2273.html
- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFKA8
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
