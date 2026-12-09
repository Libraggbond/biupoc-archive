---
title: Red Hat Advanced Cluster Management 跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: ''
product: Red Hat
published: '2025-01-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5aSX62Z50QevJOelvU9_YHSV1ArsqkFD-B3Z7OlSR-xdMfMqpGh83gsKRTIS4LAMFMBPXx6SrWhEoeF7D-jThv8AelG2Vaw275XPAx9l
references:
- https://cve.imfht.com/detail/CVE-2022-4975
- https://www.knowsafe.com/ti/info/0/992936
- https://access.redhat.com/security/cve/cve-2025-5198
- https://access.redhat.com/security/cve/cve-2025-15599
- https://vuldb.com/vuln/292620
- https://access.redhat.com/security/cve/cve-2026-22610
- https://access.redhat.com/errata/RHSA-2024:11381
- https://access.redhat.com/security/cve/CVE-2025-66412
- https://access.redhat.com/security/cve/cve-2026-22029
- https://www.cybersecurity-help.cz/vdb/SB2025021412
---

# Red Hat Advanced Cluster Management 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5aSX62Z50QevJOelvU9_YHSV1ArsqkFD-B3Z7OlSR-xdMfMqpGh83gsKRTIS4LAMFMBPXx6SrWhEoeF7D-jThv8AelG2Vaw275XPAx9l) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：Red Hat
- **收录日期**：2025-01-24
- **PoC 状态**：Not yet public

## 描述

Red Hat Advanced Cluster Management是美国红帽（Red Hat）公司的一个控制台集群控制软件。 Red Hat Advanced Cluster Management存在跨站脚本漏洞，该漏洞源于在门户中呈现表视图时，前端会生成一个 DOM 表元素，然后使用 innerHTML 填充数据。由于呈现的数据可以被控制，可能导致跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2022-4975
- https://www.knowsafe.com/ti/info/0/992936
- https://access.redhat.com/security/cve/cve-2025-5198
- https://access.redhat.com/security/cve/cve-2025-15599
- https://vuldb.com/vuln/292620
- https://access.redhat.com/security/cve/cve-2026-22610
- https://access.redhat.com/errata/RHSA-2024:11381
- https://access.redhat.com/security/cve/CVE-2025-66412
- https://access.redhat.com/security/cve/cve-2026-22029
- https://www.cybersecurity-help.cz/vdb/SB2025021412
