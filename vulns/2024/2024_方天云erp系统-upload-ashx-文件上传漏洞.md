---
title: 方天云ERP系统 /Upload.ashx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2024
vendor: ''
product: 方天云ERP系统
published: '2024-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RJK8Ln250YWZ4kSd_9oDLu-rIF2CIuzjKLuJgtCcFLyPKVKfNJswtlyHX-CdV4WM5J8XR9lSBo8Y36G2wfz-oaCfC9BmINxspcNXAuk
references: []
---

# 方天云ERP系统 /Upload.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RJK8Ln250YWZ4kSd_9oDLu-rIF2CIuzjKLuJgtCcFLyPKVKfNJswtlyHX-CdV4WM5J8XR9lSBo8Y36G2wfz-oaCfC9BmINxspcNXAuk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2024
- **影响产品**：方天云ERP系统
- **收录日期**：2024-10-12
- **PoC 状态**：Not yet public

## 描述

方天云智慧平台系统，作为方天科技公司的重要产品，是一款面向企业全流程的业务管理功能平台，集成了ERP(企业资源规划)MES(车间执行系统)、APS(先进规划与排程)、PLM(产品生命周期)、CRM(客户关系管理)等多种功能模块，旨在通过云端服务为企业提供数字化、智能化的管理解决方案。方天云智慧平台系统 Upload .ashx 接口处存在任意文件上传漏洞，未经身份验证的攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
