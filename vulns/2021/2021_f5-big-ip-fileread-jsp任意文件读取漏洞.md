---
title: F5 BIG-IP fileRead.jsp任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: f5
product: F5 BIG-IP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vtRrga9wOCUYrBb5Bm7rlxS5nGc0_Lp0tZocJVt36Ny5g-TolUTf6qEXNl1DXfmb9nNbt7bjMyHmJD06juQzVtsMGP7MDLVZ2g
references:
- https://www.ddpoc.com/DVB-2021-2083.html
---

# F5 BIG-IP fileRead.jsp任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vtRrga9wOCUYrBb5Bm7rlxS5nGc0_Lp0tZocJVt36Ny5g-TolUTf6qEXNl1DXfmb9nNbt7bjMyHmJD06juQzVtsMGP7MDLVZ2g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：F5 BIG-IP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

F5 BIG-IP是美国F5公司的一款集成了网络流量管理、应用程序安全管理、负载均衡等功能的应用交付平台。F5BIG-IP中存在安全漏洞。攻击者可利用该漏洞执行任意的系统命令、创建或删除文件，关闭服务/执行任意的Java代码，可能完全入侵系统。以下产品及版本受到影响：F5BIG-IP15.1.0版本，15.0.0版本，14.1.0版本至14.1.2版本，13.1.0版本至13.1.3版本，12.1.0版本至12.1.5版本，11.6.1版本至11.6.5版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2083.html
