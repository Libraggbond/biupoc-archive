---
title: 悟空CRM /CrmCustomer/queryPageList 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: 悟空CRM
published: '2026-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XZP1MuXPRXSl710ccXrxh60kHnhwjifu-BHPn8cm0tRdYoHXanP-5RGMbZ18JUoeoWgpLzs19P4IlBgKz5Lq6H8pwf0i9YzjOWm8-bXK5iHGIw
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%82%9F%E7%A9%BACRM/%E6%82%9F%E7%A9%BACRM9.0-fastjson%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2024-23052).md
- https://cn-sec.com/archives/2842251.html
- https://cn-sec.com/archives/2840609.html
---

# 悟空CRM /CrmCustomer/queryPageList 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XZP1MuXPRXSl710ccXrxh60kHnhwjifu-BHPn8cm0tRdYoHXanP-5RGMbZ18JUoeoWgpLzs19P4IlBgKz5Lq6H8pwf0i9YzjOWm8-bXK5iHGIw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：悟空CRM
- **收录日期**：2026-01-16
- **PoC 状态**：Not yet public

## 描述

悟空CRM是一款永久开源免费的CRM管理系统，悟空CRM是基于JAVA/PHP多语言的B/S架构的管理软件，为企业提供行业专属的crm客户管理方案。该系统 /CrmCustomer/queryPageList 接口存在代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%82%9F%E7%A9%BACRM/%E6%82%9F%E7%A9%BACRM9.0-fastjson%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2024-23052).md
- https://cn-sec.com/archives/2842251.html
- https://cn-sec.com/archives/2840609.html
