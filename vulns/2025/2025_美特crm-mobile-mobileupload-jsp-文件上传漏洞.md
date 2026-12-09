---
title: 美特CRM /mobile/mobileupload.jsp 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传,HW-2025
vendor: 美特
product: 美特CRM
published: '2025-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AO17bMwCbSXP7DsgzfRMHqLEEXoKrWqf9ZHigEWzPxIrF6l6X2spOclWBTDjnECd0EMAo0S18q4DfkXrpZjgGCmagYEttmNDefY
references:
- https://mrxn.net/jswz/metasoft-mobileupload-fileupload-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7039.html
- https://cn-sec.com/archives/2742752.html
- https://cn-sec.com/archives/4786040.html
- https://www.ddpoc.com/DVB-2021-2062.html
- https://vuldb.com/submit/611288
- https://nosec.org/m/share/5895.html
---

# 美特CRM /mobile/mobileupload.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AO17bMwCbSXP7DsgzfRMHqLEEXoKrWqf9ZHigEWzPxIrF6l6X2spOclWBTDjnECd0EMAo0S18q4DfkXrpZjgGCmagYEttmNDefY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传,HW-2025
- **影响产品**：美特CRM
- **收录日期**：2025-07-14
- **PoC 状态**：Not yet public

## 描述

美特CRM是一款客户关系管理系统。该系统的/mobile/mobileupload.jsp接口存在任意文件上传漏洞，攻击者可以通过该漏洞上传恶意文件（如webshell），从而在受影响的服务器上执行任意代码，导致敏感信息泄露、数据篡改或服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/metasoft-mobileupload-fileupload-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7039.html
- https://cn-sec.com/archives/2742752.html
- https://cn-sec.com/archives/4786040.html
- https://www.ddpoc.com/DVB-2021-2062.html
- https://vuldb.com/submit/611288
- https://nosec.org/m/share/5895.html
