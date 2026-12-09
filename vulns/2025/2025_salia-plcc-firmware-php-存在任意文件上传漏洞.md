---
title: Salia PLCC firmware.php 存在任意文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: ''
product: SaliaPLCCfirmware
published: '2025-06-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C85hTQALefVtJXfzJ5897D29BXPyaJlPV6WOpqtweQIBqdPZG3S39vPZqBhnR8evrEhYFiKLARlDI9srIFIKVnG6vHddGoOxTL2iihJ-9T5u
references:
- https://github.com/YZS17/CVE/blob/main/Salia_PLCC/Salia_PLCC_Slave_v2.2.0_File_Upload.md
- https://mrxn.net/jswz/salia-firmware-upload-rce.html
- https://cn-sec.com/archives/5065570.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-5873
- https://www.cve.org/CVERecord?id=CVE-2025-5873
- https://vuldb.com/?id.311632
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.isssource.com/no-fix-for-hardy-barth-salia-ev-charge-controller/
---

# Salia PLCC firmware.php 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C85hTQALefVtJXfzJ5897D29BXPyaJlPV6WOpqtweQIBqdPZG3S39vPZqBhnR8evrEhYFiKLARlDI9srIFIKVnG6vHddGoOxTL2iihJ-9T5u) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：SaliaPLCCfirmware
- **收录日期**：2025-06-02
- **PoC 状态**：Not yet public

## 描述

Salia PLCC firmware.php 存在任意文件上传漏洞，允许未授权攻击者利用此漏洞向服务器上传任意文件，如 php 文件进行代码执行获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/YZS17/CVE/blob/main/Salia_PLCC/Salia_PLCC_Slave_v2.2.0_File_Upload.md
- https://mrxn.net/jswz/salia-firmware-upload-rce.html
- https://cn-sec.com/archives/5065570.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-5873
- https://www.cve.org/CVERecord?id=CVE-2025-5873
- https://vuldb.com/?id.311632
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.isssource.com/no-fix-for-hardy-barth-salia-ev-charge-controller/
