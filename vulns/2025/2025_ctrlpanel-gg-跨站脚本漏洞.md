---
title: CtrlPanel-gg 跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: ''
product: Panel
published: '2025-02-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6EhsL3TGvIHHnTIhSO5XDUOn2JX7ZkhwdEgDjaIZ20XBsNv_N8elZZdUzEFY0Un05TFGzdYtuXK3bA
references:
- https://github.com/Ctrlpanel-gg/panel/security/advisories/GHSA-2q43-grv2-jxwh
- https://nvd.nist.gov/vuln/detail/CVE-2025-25203
- https://avd.aliyun.com/detail?id=AVD-2025-25203
- https://cvefeed.io/vuln/detail/CVE-2025-25203
- https://github.com/Ctrlpanel-gg/panel/security
- https://www.cve.org/CVERecord?id=CVE-2025-25203
---

# CtrlPanel-gg 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6EhsL3TGvIHHnTIhSO5XDUOn2JX7ZkhwdEgDjaIZ20XBsNv_N8elZZdUzEFY0Un05TFGzdYtuXK3bA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：Panel
- **收录日期**：2025-02-15
- **PoC 状态**：Not yet public

## 描述

CtrlPanel-gg是CtrlPanel-gg开源的一个易于使用且免费的计费解决方案。 CtrlPanel-gg 1.0之前版本存在跨站脚本漏洞，该漏洞源于在创建工单期间对优先级字段的输入验证不足以及在主持人面板中不安全地呈现此字段，导致跨站脚本(XSS)漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Ctrlpanel-gg/panel/security/advisories/GHSA-2q43-grv2-jxwh
- https://nvd.nist.gov/vuln/detail/CVE-2025-25203
- https://avd.aliyun.com/detail?id=AVD-2025-25203
- https://cvefeed.io/vuln/detail/CVE-2025-25203
- https://github.com/Ctrlpanel-gg/panel/security
- https://www.cve.org/CVERecord?id=CVE-2025-25203
