---
title: 智邦国际ERP /SYSN/json/pcclient/GetPrintTemplate.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 智邦国际ERP
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zW7nwVymopmNHH3wDse1oej9VRDj_KJcY6Bk6coOxIrdYy-VLLtEu8ecxoxNfYHArOVVF00ZA4zG1kkm4i8ISEl6Ro5ULVnn8aQe-y5qRzLQAsxHqBmzwMFrOTCNdsQyy0hzaTY
references:
- https://www.ddpoc.com/DVB-2024-8258.html
- https://cn-sec.com/archives/3527266.html
- https://www.ddpoc.com/DVB-2021-2941.html
- https://cn-sec.com/archives/2432933.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP-GetPersonalSealData.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 智邦国际ERP /SYSN/json/pcclient/GetPrintTemplate.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zW7nwVymopmNHH3wDse1oej9VRDj_KJcY6Bk6coOxIrdYy-VLLtEu8ecxoxNfYHArOVVF00ZA4zG1kkm4i8ISEl6Ro5ULVnn8aQe-y5qRzLQAsxHqBmzwMFrOTCNdsQyy0hzaTY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：智邦国际ERP
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

智邦国际ERP的/SYSN/json/pcclient/GetPrintTemplate.ashx接口存在SQL注入漏洞，攻击者可通过构造恶意请求注入SQL语句。利用该漏洞可探测数据库版本、类型、库名、系统用户等信息，进一步获取管理员账号密码、业务数据、客户信息等敏感内容，高权限场景下可能写入后门程序，最终控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-8258.html
- https://cn-sec.com/archives/3527266.html
- https://www.ddpoc.com/DVB-2021-2941.html
- https://cn-sec.com/archives/2432933.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP-GetPersonalSealData.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
