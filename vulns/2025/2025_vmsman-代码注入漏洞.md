---
title: VMSMan 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: VMSMan
published: '2025-05-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/caofNPsRCPBB8_oYSp7g8Uf-KHgFXec9NEYPI5Dr2qjK6DWQhCUyv1m6IHnhfd9ubLgCbw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-4075
- https://cve.imfht.com/detail/CVE-2025-4075
- https://vuldb.com/?id.306512
- https://vuldb.com/?submit.560212
---

# VMSMan 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/caofNPsRCPBB8_oYSp7g8Uf-KHgFXec9NEYPI5Dr2qjK6DWQhCUyv1m6IHnhfd9ubLgCbw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：VMSMan
- **收录日期**：2025-05-02
- **PoC 状态**：Not yet public

## 描述

VMSMan是VMSMan公司的一个远程控制和远程脚本解决方案。 VMSMan 20250416及之前版本存在代码注入漏洞，该漏洞源于文件/login.php中参数Email处理不当，可能导致跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-4075
- https://cve.imfht.com/detail/CVE-2025-4075
- https://vuldb.com/?id.306512
- https://vuldb.com/?submit.560212
