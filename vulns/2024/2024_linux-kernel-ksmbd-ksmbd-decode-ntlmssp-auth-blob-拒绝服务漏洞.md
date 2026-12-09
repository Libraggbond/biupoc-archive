---
title: Linux Kernel ksmbd ksmbd_decode_ntlmssp_auth_blob 拒绝服务漏洞
cve: ''
severity: 高危
type: Dos
vendor: ''
product: Linux Kernel ksmbd
published: '2024-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SyUKoyrywQqzANvceTxF9D5XOiwtIbec2hBEqs76ZcVhhot3QPb98vfwlOpmSps0UCVRr-XfmMeMRBwScyg4Ad1suLWKyuQK12JAKMYqFlOViMoniy_J024
references:
- https://avd.aliyun.com/detail?id=AVD-2023-0210
- https://www.sonicwall.com/blog/linux-kernel-ksmbd-integer-underflow-vulnerability
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2023-0210
- https://www.sysdig.com/blog/cve-2023-0210-linux-kernel-unauthenticated-remote-heap-overflow
- https://security-tracker.debian.org/tracker/CVE-2023-52440
- https://nvd.nist.gov/vuln/detail/CVE-2023-52440
- https://explore.alas.aws.amazon.com/CVE-2023-52440.html
- https://www.openwall.com/lists/linux-distros/2022/12/25/2
---

# Linux Kernel ksmbd ksmbd_decode_ntlmssp_auth_blob 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SyUKoyrywQqzANvceTxF9D5XOiwtIbec2hBEqs76ZcVhhot3QPb98vfwlOpmSps0UCVRr-XfmMeMRBwScyg4Ad1suLWKyuQK12JAKMYqFlOViMoniy_J024) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dos
- **影响产品**：Linux Kernel ksmbd
- **收录日期**：2024-03-07
- **PoC 状态**：Not yet public

## 描述

Linux内核存在拒绝服务漏洞。此漏洞是由于ksmbd_decode_ntlmssp_auth_blob函数中存在整数溢出导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-0210
- https://www.sonicwall.com/blog/linux-kernel-ksmbd-integer-underflow-vulnerability
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2023-0210
- https://www.sysdig.com/blog/cve-2023-0210-linux-kernel-unauthenticated-remote-heap-overflow
- https://security-tracker.debian.org/tracker/CVE-2023-52440
- https://nvd.nist.gov/vuln/detail/CVE-2023-52440
- https://explore.alas.aws.amazon.com/CVE-2023-52440.html
- https://www.openwall.com/lists/linux-distros/2022/12/25/2
