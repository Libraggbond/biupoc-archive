---
title: Parallels Desktop 后置链接漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: ''
product: Parallels Desktop
published: '2025-02-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/25YSWqxk_DTo7zJDb0Glut56Fv-Rtad0bhHo-0f7O3rPb6xQcqf9l77s3E-aLjDCah3aaprCgMud0MyKCz8V
references:
- https://cve.imfht.com/detail/CVE-2025-0413
- https://www.nsfocus.net/vulndb/124905
- https://cve.imfht.com/detail/CVE-2023-50226
- https://cve.imfht.com/vendor/Parallels
- https://kb.parallels.com/en/130944
- https://hoploninfosec.com/parallels-desktop-0-day-vulnerability
- https://www.nsfocus.net/vulndb/124264
- https://kb.parallels.com/en/125013
- https://www.bleepingcomputer.com/news/security/exploits-for-unpatched-parallels-desktop-flaw-give-root-on-macs/
---

# Parallels Desktop 后置链接漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/25YSWqxk_DTo7zJDb0Glut56Fv-Rtad0bhHo-0f7O3rPb6xQcqf9l77s3E-aLjDCah3aaprCgMud0MyKCz8V) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Parallels Desktop
- **收录日期**：2025-02-07
- **PoC 状态**：Not yet public

## 描述

Parallels Desktop是美国Parallels公司的一套适用于macOS平台的虚拟机软件。 Parallels Desktop存在后置链接漏洞，该漏洞源于Technical Data Reporter组件中存在一个问题，通过创建符号链接，可以滥用该服务来更改任意文件的权限，从而提升权限并以root用户身份执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-0413
- https://www.nsfocus.net/vulndb/124905
- https://cve.imfht.com/detail/CVE-2023-50226
- https://cve.imfht.com/vendor/Parallels
- https://kb.parallels.com/en/130944
- https://hoploninfosec.com/parallels-desktop-0-day-vulnerability
- https://www.nsfocus.net/vulndb/124264
- https://kb.parallels.com/en/125013
- https://www.bleepingcomputer.com/news/security/exploits-for-unpatched-parallels-desktop-flaw-give-root-on-macs/
