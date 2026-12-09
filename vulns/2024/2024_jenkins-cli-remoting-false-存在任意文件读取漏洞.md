---
title: Jenkins /cli?remoting=false 存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件下载/读取
vendor: jenkins
product: Jenkins
published: '2024-01-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/H14B5xpzBMd8jhSpqrythnI8D3cYRzsh5a1tuqss72L0RjEBG7PjgY8s6LStgtHS4j7MiA-_TAQ_fBs5fRtqkiWmOxaWYW_vfpfPrDQDfevemiDGCQ
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=10349
---

# Jenkins /cli?remoting=false 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H14B5xpzBMd8jhSpqrythnI8D3cYRzsh5a1tuqss72L0RjEBG7PjgY8s6LStgtHS4j7MiA-_TAQ_fBs5fRtqkiWmOxaWYW_vfpfPrDQDfevemiDGCQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件下载/读取
- **影响产品**：Jenkins
- **收录日期**：2024-01-26
- **PoC 状态**：Not yet public

## 描述

Jenkins是Jenkins开源的一个应用软件。一个开源自动化服务器Jenkins提供了数百个插件来支持构建，部署和自动化任何项目。Jenkins 2.441及之前版本、LTS 2.426.2及之前版本存在安全漏洞，该漏洞源于允许未经身份验证的攻击者读取Jenkins控制器文件系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=10349
