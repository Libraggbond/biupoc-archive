---
title: 明源地产ERP系统 WFWebService.asmx 存在反序列化远程代码执行漏洞
cve: ''
severity: 严重
type: 远程命令执行,反序列化漏洞
vendor: 明源云
product: 明源地产ERP
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RqPPYqy_pv9W142Pz62po_x9inoYYa2zrGJDxmzjPUNuJevgvH_XysV6Jl64Cwq9wQ2Ns6RdktaKojCzInsMFMtMLKqiCPivD-y_8XMWUVpASFU67A-ezsXsZogBz9mukkLGLneFCzTqAaH3HA
references: []
---

# 明源地产ERP系统 WFWebService.asmx 存在反序列化远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RqPPYqy_pv9W142Pz62po_x9inoYYa2zrGJDxmzjPUNuJevgvH_XysV6Jl64Cwq9wQ2Ns6RdktaKojCzInsMFMtMLKqiCPivD-y_8XMWUVpASFU67A-ezsXsZogBz9mukkLGLneFCzTqAaH3HA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行,反序列化漏洞
- **影响产品**：明源地产ERP
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

明源地产ERP系统是一款集房源、客源、销售、财务、人力资源等功能于一身的综合性信息管理平台，旨在打通房地产企业各个部门之间的信息壁垒，实现资源优化配置，提高企业运营效率。该系统依托先进的技术支持，为用户提供简单、便捷的操作界面，满足房地产企业在销售、财务、人力等多个环节的精细化管理需求。房产erp系统对外部传入的序列化数据没有进行合理的校验，导致存在反序列化漏洞，攻击者可执行代码获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
