---
title: Ivanti 多款产品缓冲区溢出漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Ivanti
published: '2025-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0wF2GaDiOBvVBdM9Bjv9iKfoohFhOiVNyd9-w7-rqzvmsbEBEBoNVaFH0CTIpPEu3WdvQOywU8myvDRBXAxlzJ5Q6w
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-0282
- https://nvd.nist.gov/vuln/detail/CVE-2025-22457
- https://forums.ivanti.com/s/article/Security-Advisory-Ivanti-Connect-Secure-Policy-Secure-ZTA-Gateways-CVE-2025-0282-CVE-2025-0283
- https://forums.ivanti.com/s/article/April-Security-Advisory-Ivanti-Connect-Secure-Policy-Secure-ZTA-Gateways-CVE-2025-22457
- https://cn-sec.com/archives/3627660.html
- https://zhuanlan.zhihu.com/p/23617136118
- https://www.rapid7.com/blog/post/2025/04/03/etr-ivanti-connect-secure-cve-2025-22457-exploited-in-the-wild/
- https://unit42.paloaltonetworks.com/threat-brief-ivanti-cve-2025-0282-cve-2025-0283/
- https://nsfocusglobal.com/alert-of-buffer-overflow-vulnerabilities-in-multiple-ivanti-products-cve-2025-0282/
- https://www.truesec.com/hub/blog/cve-2025-22457-ivanti-buffer-overflow-vulnerability
- https://avd.aliyun.com/product?prod=neurons_for_zero-trust_access
---

# Ivanti 多款产品缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0wF2GaDiOBvVBdM9Bjv9iKfoohFhOiVNyd9-w7-rqzvmsbEBEBoNVaFH0CTIpPEu3WdvQOywU8myvDRBXAxlzJ5Q6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Ivanti
- **收录日期**：2025-01-09
- **PoC 状态**：Not yet public

## 描述

Ivanti Connect Secure、Ivanti Policy Secure 和 Ivanti Neurons for ZTA 网关中存在一个基于堆栈的缓冲区溢出漏洞，未经身份验证的远程攻击者可以在易受攻击的设备上实现远程代码执行。影响版本：22.7R2 <= Ivanti Connect Secure <= 22.7R2.422.7R1 <= Ivanti Policy Secure <= 22.7R1.222.7R2 <= Ivanti Neurons for ZTA <= 22.7R2.3

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-0282
- https://nvd.nist.gov/vuln/detail/CVE-2025-22457
- https://forums.ivanti.com/s/article/Security-Advisory-Ivanti-Connect-Secure-Policy-Secure-ZTA-Gateways-CVE-2025-0282-CVE-2025-0283
- https://forums.ivanti.com/s/article/April-Security-Advisory-Ivanti-Connect-Secure-Policy-Secure-ZTA-Gateways-CVE-2025-22457
- https://cn-sec.com/archives/3627660.html
- https://zhuanlan.zhihu.com/p/23617136118
- https://www.rapid7.com/blog/post/2025/04/03/etr-ivanti-connect-secure-cve-2025-22457-exploited-in-the-wild/
- https://unit42.paloaltonetworks.com/threat-brief-ivanti-cve-2025-0282-cve-2025-0283/
- https://nsfocusglobal.com/alert-of-buffer-overflow-vulnerabilities-in-multiple-ivanti-products-cve-2025-0282/
- https://www.truesec.com/hub/blog/cve-2025-22457-ivanti-buffer-overflow-vulnerability
- https://avd.aliyun.com/product?prod=neurons_for_zero-trust_access
