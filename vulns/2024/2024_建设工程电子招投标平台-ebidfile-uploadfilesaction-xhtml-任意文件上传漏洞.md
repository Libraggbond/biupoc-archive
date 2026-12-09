---
title: 建设工程电子招投标平台 /ebidfile/uploadfilesAction.xhtml 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 建设工程电子招投标平台
published: '2024-10-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/05zELQsjF9bLJh7SSfigicLT3aQiU0UBS5l4zzusngSKtlu3WR-7vbVApJJrOWjaDimhocv3Ds-oskQapoFabd2aNdrdFxUSYCF8xdf5aLYxF3spWDjPlAwzC9kXrboV_FrGHFlLS9-v-H-kvM3ejesqD7IIjaA
references:
- https://stack.chaitin.com/vuldb/detail/a530d330-7e75-48af-b1e9-b87f12ae0057
---

# 建设工程电子招投标平台 /ebidfile/uploadfilesAction.xhtml 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/05zELQsjF9bLJh7SSfigicLT3aQiU0UBS5l4zzusngSKtlu3WR-7vbVApJJrOWjaDimhocv3Ds-oskQapoFabd2aNdrdFxUSYCF8xdf5aLYxF3spWDjPlAwzC9kXrboV_FrGHFlLS9-v-H-kvM3ejesqD7IIjaA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：建设工程电子招投标平台
- **收录日期**：2024-10-11
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a530d330-7e75-48af-b1e9-b87f12ae0057
