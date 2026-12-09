---
title: CrushFTP 存在服务端模板注入漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: FTP
published: '2024-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LUXRuSnylhrZdjj-YFhT91DY_ulJz3fLgWnuhjPrMjvVqVMljaHk8O6EN9q8CCD7MsYryp4VF0-ir1BDUiTFU5BqbJ2O
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11102
---

# CrushFTP 存在服务端模板注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LUXRuSnylhrZdjj-YFhT91DY_ulJz3fLgWnuhjPrMjvVqVMljaHk8O6EN9q8CCD7MsYryp4VF0-ir1BDUiTFU5BqbJ2O) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：FTP
- **收录日期**：2024-04-25
- **PoC 状态**：Not yet public

## 描述

CrushFTP是一款文件传输服务器。CrushFTP 10.7.1 和 11.1.0 之前版本存在安全漏洞，该漏洞源于允许低权限的远程攻击者从 VFS 沙箱之外的文件系统读取文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11102
