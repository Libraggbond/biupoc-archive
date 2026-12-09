---
title: Placement Management System /resume_upload.php 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: Placement Management System
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HNMesPjpXM7U9gp-U_rNfYRHekZbdFQNUMw9qm4xZZXFbfW2C9xzf2S2qNAZVlLVXJaSDgEQYucis8e7CS5VyxV86Bl0rBOrBoykldLWhMHi6kp7zEGJ1dyVnNxN
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-7450
- https://vuldb.com/vuln/273541
- https://vuldb.com/submit/383860
- https://github.com/DeepMountains/Mirage/blob/main/CVE11-2.md
- https://vi.strobes.co/cve/CVE-2024-7450
- https://www.threatquarters.com/cves/CVE-2024-7450
---

# Placement Management System /resume_upload.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HNMesPjpXM7U9gp-U_rNfYRHekZbdFQNUMw9qm4xZZXFbfW2C9xzf2S2qNAZVlLVXJaSDgEQYucis8e7CS5VyxV86Bl0rBOrBoykldLWhMHi6kp7zEGJ1dyVnNxN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：Placement Management System
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

Placement Management System是itsourcecode开源的一个放置管理系统。 Placement Management System 1.0 版本存在代码问题漏洞，该漏洞源于 /resume_upload.php 文件的 Image Handler 组件的 fileToUpload 参数包含一个不受限制的文件上传漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-7450
- https://vuldb.com/vuln/273541
- https://vuldb.com/submit/383860
- https://github.com/DeepMountains/Mirage/blob/main/CVE11-2.md
- https://vi.strobes.co/cve/CVE-2024-7450
- https://www.threatquarters.com/cves/CVE-2024-7450
