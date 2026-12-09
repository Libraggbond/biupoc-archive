---
title: 'easyimage-download-upload: EasyImage manager.php 后台任意文件上传漏洞'
cve: ''
severity: 高危
type: ''
vendor: ''
product: EasyImage
published: '2025-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C2GwLBAAh5PjZM5oTGDsIUhyV-_SQRkMcu9E23jg1fATIESOn4QFX3NMpmzEAhVykjZpTDnkwIWkKp7KOv0MlqEBrf6tFwUuAem_waEBETmN_7wkP-NTCe3LstuiO-Eofwkb
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/EasyImage-manager.php-%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1717820.html
- https://www.saury.net/comprehensive/docs/web-poc/page/7
- https://github.com/advisories/GHSA-6gr4-9gjr-4gw8
- https://gist.github.com/CongSec/cd3d3ee57b8e6f83c7038e2263c15120
- https://www.saury.net/poc-navigation
- https://cn-sec.com/archives/3240182.html
- https://github.com/Threekiii/Awesome-POC
- https://peiqi.wgpsec.org/dynamic/
---

# easyimage-download-upload: EasyImage manager.php 后台任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C2GwLBAAh5PjZM5oTGDsIUhyV-_SQRkMcu9E23jg1fATIESOn4QFX3NMpmzEAhVykjZpTDnkwIWkKp7KOv0MlqEBrf6tFwUuAem_waEBETmN_7wkP-NTCe3LstuiO-Eofwkb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EasyImage
- **收录日期**：2025-09-01
- **PoC 状态**：Not yet public

## 描述

EasyImage manager.php 存在任意文件上传漏洞，攻击者通过漏洞可以上传恶意文件到服务器获取服务器权限app="EasyImage-简单图床"

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/EasyImage-manager.php-%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1717820.html
- https://www.saury.net/comprehensive/docs/web-poc/page/7
- https://github.com/advisories/GHSA-6gr4-9gjr-4gw8
- https://gist.github.com/CongSec/cd3d3ee57b8e6f83c7038e2263c15120
- https://www.saury.net/poc-navigation
- https://cn-sec.com/archives/3240182.html
- https://github.com/Threekiii/Awesome-POC
- https://peiqi.wgpsec.org/dynamic/
