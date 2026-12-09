---
title: 月子护理ERP管理平台 UploadHandler 存在任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 月子护理ERP管理平台
published: '2024-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5wFbxTPt41rLVbTWjOQWnzRCuHlU3Dn9X66puoMx0wNqTXFNH7oRHIb8TROW3AGCDdNqdZKFjOC6PBA4x-0ry2fhjMP6kN51oZcL9imBilk1YN2O10mCAQiwLB42sdudd9x6
references:
- https://mrxn.net/jswz/mamabaohe-UploadHandler-url-fileread.html
- https://cn-sec.com/archives/4629840.html
- https://www.ddpoc.com/DVB-2025-9382.html
- https://mrxn.net/jswz/mamabaohe-UpLoadHandler-rce.html
---

# 月子护理ERP管理平台 UploadHandler 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5wFbxTPt41rLVbTWjOQWnzRCuHlU3Dn9X66puoMx0wNqTXFNH7oRHIb8TROW3AGCDdNqdZKFjOC6PBA4x-0ry2fhjMP6kN51oZcL9imBilk1YN2O10mCAQiwLB42sdudd9x6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：月子护理ERP管理平台
- **收录日期**：2024-12-24
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/mamabaohe-UploadHandler-url-fileread.html
- https://cn-sec.com/archives/4629840.html
- https://www.ddpoc.com/DVB-2025-9382.html
- https://mrxn.net/jswz/mamabaohe-UpLoadHandler-rce.html
