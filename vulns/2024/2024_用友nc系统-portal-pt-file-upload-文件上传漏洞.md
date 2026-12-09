---
title: 用友NC系统 /portal/pt/file/upload 文件上传漏洞
cve: ''
severity: 严重
type: HW-2024,文件上传
vendor: 用友
product: 用友NC系统
published: '2024-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gfNuLTKcxAlfCktK69kMDCMsJX1YM2wM_2CMjLBU6ukdk8WCiAluyG-Yf0Wp9WBpAqsbG0VlWIlSW07-OjWBFDv__o4X_5Z-x6m5b4gjUHIV_tc
references: []
---

# 用友NC系统 /portal/pt/file/upload 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gfNuLTKcxAlfCktK69kMDCMsJX1YM2wM_2CMjLBU6ukdk8WCiAluyG-Yf0Wp9WBpAqsbG0VlWIlSW07-OjWBFDv__o4X_5Z-x6m5b4gjUHIV_tc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：HW-2024,文件上传
- **影响产品**：用友NC系统
- **收录日期**：2024-10-12
- **PoC 状态**：Not yet public

## 描述

用友NC是用友网络科技股份有限公司推出的一款面向大型企业的高端企业管理软件，旨在通过全面集成的ERP系统帮助企业实现财务管理、供应链管理、人力资源管理等业务模块的数字化和智能化转型。用友NC nc.uap.lfw.file.FileManager接口处存在任意上传漏洞，攻击者可通过该漏洞在服务器端执行任意代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
