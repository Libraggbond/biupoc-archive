---
title: CrushFTP /WebInterface/function 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: crushftp
product: CrushFTP
published: '2024-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Vl_hGwYrRYG85HBCYg-H9JVDNbBIg-KNg1wPU8Av6ijA8dPz5ODpfXw89WBSrKvD-SVMDfK2bGBPHoxUT0WiBtIRohk1nwoIGYdAIgU
references:
- https://gobysec.net/updates#CrushFTP
---

# CrushFTP /WebInterface/function 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vl_hGwYrRYG85HBCYg-H9JVDNbBIg-KNg1wPU8Av6ijA8dPz5ODpfXw89WBSrKvD-SVMDfK2bGBPHoxUT0WiBtIRohk1nwoIGYdAIgU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：CrushFTP
- **收录日期**：2024-04-26
- **PoC 状态**：Not yet public

## 描述

CrushFTP是一款支持FTP、FTPS、SFTP、HTTP、HTTPS等协议的跨平台FTP服务器软件。&nbsp;CrushFTP 10.7.1版本之前和11.1.0版本之前存在服务器端模板注入漏洞，可能导致未经身份验证的威胁者从虚拟文件系统（VFS）沙箱外部的文件系统读取文件、绕过身份验证获得管理访问权限，并在服务器上远程执行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#CrushFTP
