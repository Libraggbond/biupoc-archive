---
title: SolarWinds Serv-U FTP 存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件下载/读取
vendor: ''
product: FTP
published: '2024-06-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uMyfxD8x4wCqmdkh52WXFVC2cguuhfQ-z0Mlt1jGe9LrB_2W61Rf2RovluDkl1TuvRszQDBk4Ofu_Qrghv5vTRMMpYGQeHDLG9-YnIkFLg
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11478
---

# SolarWinds Serv-U FTP 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uMyfxD8x4wCqmdkh52WXFVC2cguuhfQ-z0Mlt1jGe9LrB_2W61Rf2RovluDkl1TuvRszQDBk4Ofu_Qrghv5vTRMMpYGQeHDLG9-YnIkFLg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件下载/读取
- **影响产品**：FTP
- **收录日期**：2024-06-18
- **PoC 状态**：Not yet public

## 描述

SolarWinds Serv-U File Server是美国SolarWinds公司的一款文件传输服务器。SolarWinds Serv-U存在路径遍历漏洞，该漏洞源于容易受到目录横向的影响，允许访问读取主机上的敏感文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11478
