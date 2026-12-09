---
title: Acquia Mautic Tracking Pixel 存储型 XSS 漏洞
cve: ''
severity: 中危
type: XSS
vendor: acquia
product: Mautic
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Fi_4C-B2qT6tZOGq0DBBedeQiCR4E-W4-0dbOmgSygvQFmrn_xhtdyckY0BLzzCkgj7-v54g38O4BXlciTa0f5GnQZVPl12M284
references:
- https://github.com/mautic/mautic/security/advisories/GHSA-pjpc-87mp-4332
- https://github.com/advisories/GHSA-pjpc-87mp-4332
- https://www.fortiguard.com/encyclopedia/ips/51688
- https://feedly.com/cve/CVE-2022-25772
- https://autoupdate.ngfw.forcepoint.com/download/dynup/sgpkg-1983-SUMMARY.html
- https://www.anquanke.com/post/id/229544
---

# Acquia Mautic Tracking Pixel 存储型 XSS 漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fi_4C-B2qT6tZOGq0DBBedeQiCR4E-W4-0dbOmgSygvQFmrn_xhtdyckY0BLzzCkgj7-v54g38O4BXlciTa0f5GnQZVPl12M284) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Mautic
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Mautic 存在一个跨站脚本漏洞，该漏洞是由于应用程序从跟踪像素收集的用户元数据处理不当造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/mautic/mautic/security/advisories/GHSA-pjpc-87mp-4332
- https://github.com/advisories/GHSA-pjpc-87mp-4332
- https://www.fortiguard.com/encyclopedia/ips/51688
- https://feedly.com/cve/CVE-2022-25772
- https://autoupdate.ngfw.forcepoint.com/download/dynup/sgpkg-1983-SUMMARY.html
- https://www.anquanke.com/post/id/229544
