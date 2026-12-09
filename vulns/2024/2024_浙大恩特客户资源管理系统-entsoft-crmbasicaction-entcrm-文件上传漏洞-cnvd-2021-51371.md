---
title: 浙大恩特客户资源管理系统 /entsoft/CrmBasicAction.entcrm 文件上传漏洞 （CNVD-2021-51371）
cve: ''
severity: 严重
type: 文件上传
vendor: 浙大恩特
product: 浙大恩特
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9LmmsZG_yI_UebDlztrqAdakc79ZsNTqI-Gzj7JjYgtymCdA22h38qiqrjOsRtiW37vuBJraUImPlO-0rGzuwbxdYY_-Tp0YE3azyaklrCNiykuLSPi05mR4Q55-TVprQf3fT9TLjn6n6v8aOOuvhjhp85nkk3KyJAGKsmTijLELfRgpBTZ0
references:
- https://gobysec.net/updates#Zhejiang
---

# 浙大恩特客户资源管理系统 /entsoft/CrmBasicAction.entcrm 文件上传漏洞 （CNVD-2021-51371）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9LmmsZG_yI_UebDlztrqAdakc79ZsNTqI-Gzj7JjYgtymCdA22h38qiqrjOsRtiW37vuBJraUImPlO-0rGzuwbxdYY_-Tp0YE3azyaklrCNiykuLSPi05mR4Q55-TVprQf3fT9TLjn6n6v8aOOuvhjhp85nkk3KyJAGKsmTijLELfRgpBTZ0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：浙大恩特
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

浙大恩特客户资源管理系统是一个专业的客户资源管理平台，提供高效的客户服务和支持。浙大恩特客户资源管理系统中的crmbasicaction接口存在安全漏洞，允许攻击者向系统上传任意恶意JSP文件，从而可能导致潜在的远程执行代码攻击。该漏洞可能会对系统的完整性和安全性产生严重影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Zhejiang
