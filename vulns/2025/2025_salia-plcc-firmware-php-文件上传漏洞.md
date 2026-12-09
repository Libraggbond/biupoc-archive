---
title: Salia PLCC /firmware.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,AI
vendor: ''
product: Salia PLCC
published: '2025-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8LQYgPX60YFyOGICkO57IgU72HyWBi4iyNJjiZLvGwzi0CyYa1Z9Y5egE5D0fjxIi0liMMRvqvpOxHl3Eud-BEEN3rmlZw
references:
- https://github.com/YZS17/CVE/blob/main/Salia_PLCC/Salia_PLCC_Slave_v2.2.0_File_Upload.md
- https://mrxn.net/jswz/salia-firmware-upload-rce.html
- https://cn-sec.com/archives/5065570.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-5873
- https://www.isssource.com/no-fix-for-hardy-barth-salia-ev-charge-controller/
- https://www.cve.org/CVERecord?id=CVE-2025-5873
- https://www.cvedetails.com/cve/CVE-2025-5873/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Salia/Salia%20PLCC%20cPH2%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# Salia PLCC /firmware.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8LQYgPX60YFyOGICkO57IgU72HyWBi4iyNJjiZLvGwzi0CyYa1Z9Y5egE5D0fjxIi0liMMRvqvpOxHl3Eud-BEEN3rmlZw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,AI
- **影响产品**：Salia PLCC
- **收录日期**：2025-07-22
- **PoC 状态**：Not yet public

## 描述

Salia PLCC 是一款未知系统。在其 /firmware.php 接口中发现了一个文件上传漏洞，攻击者可以通过该漏洞上传恶意文件（如 webshell），从而获取服务器权限，导致系统安全受到严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/YZS17/CVE/blob/main/Salia_PLCC/Salia_PLCC_Slave_v2.2.0_File_Upload.md
- https://mrxn.net/jswz/salia-firmware-upload-rce.html
- https://cn-sec.com/archives/5065570.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-5873
- https://www.isssource.com/no-fix-for-hardy-barth-salia-ev-charge-controller/
- https://www.cve.org/CVERecord?id=CVE-2025-5873
- https://www.cvedetails.com/cve/CVE-2025-5873/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Salia/Salia%20PLCC%20cPH2%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
