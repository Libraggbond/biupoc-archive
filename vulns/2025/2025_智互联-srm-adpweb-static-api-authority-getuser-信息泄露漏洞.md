---
title: 智互联-SRM /adpweb/static/..;/api/authority/getUser 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: 智互联SRM
published: '2025-10-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U2MZAlEWi_dJMGv-qd34R-l4TS668B3N_2iIiB3I1bmmK611f_q_1VT3k9v0aUg728tsdoOoP6B0NL-Nqh1llnZ5Qmioe44OIX8vjXhCDwxKk8K9Gw4FwC_GpzBJZUtRWZec_g
references:
- https://cn-sec.com/archives/4576297.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87SRM2.0%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3autologin%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/SRM%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87%E7%B3%BB%E7%BB%9FgetSuppliers%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 智互联-SRM /adpweb/static/..;/api/authority/getUser 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U2MZAlEWi_dJMGv-qd34R-l4TS668B3N_2iIiB3I1bmmK611f_q_1VT3k9v0aUg728tsdoOoP6B0NL-Nqh1llnZ5Qmioe44OIX8vjXhCDwxKk8K9Gw4FwC_GpzBJZUtRWZec_g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：智互联SRM
- **收录日期**：2025-10-17
- **PoC 状态**：Not yet public

## 描述

该漏洞是智互联-SRM平台的权限绕过造成的信息泄露漏洞，攻击者可通过特殊路径构造绕过前端权限控制，直接访问SRM系统的敏感后台接口。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4576297.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87SRM2.0%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3autologin%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/SRM%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87%E7%B3%BB%E7%BB%9FgetSuppliers%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
