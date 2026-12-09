---
title: 用友OA operaFileActionController 任意文件上传&覆盖漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 用友
product: 用友OA
published: '2024-07-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hNwhEWRkOI4_Ja-NUavSPIKZWAU_r8lXUGSzpoYpJ5E07zdNZG_iSapEN2VloCd-xMRHI89W75AxFjqlrSdcgmKNG3W8Hock0xKLUY5PZgap8T897K28Gm1SlsTh
references:
- https://stack.chaitin.com/vuldb/detail/4787dca2-c366-439a-9782-e15c726b3287
---

# 用友OA operaFileActionController 任意文件上传&覆盖漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hNwhEWRkOI4_Ja-NUavSPIKZWAU_r8lXUGSzpoYpJ5E07zdNZG_iSapEN2VloCd-xMRHI89W75AxFjqlrSdcgmKNG3W8Hock0xKLUY5PZgap8T897K28Gm1SlsTh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：用友OA
- **收录日期**：2024-07-30
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/4787dca2-c366-439a-9782-e15c726b3287
