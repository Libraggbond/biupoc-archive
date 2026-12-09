---
title: Crossbeam 资源管理错误漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Crossbeam
published: '2025-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1iqFYwKdOs93Km5NsyLc3h-hKzs48NmOzyMKkvyqEECz_A5L2Ki3xzfU7W_l8GqzZLd0wXXErG0eBZGSNA
references:
- https://avd.aliyun.com/detail?id=AVD-2020-35904
- https://nvd.nist.gov/vuln/detail/CVE-2025-4574
- https://github.com/crossbeam-rs/crossbeam/pull/1187
- https://rustsec.org/advisories/RUSTSEC-2025-0024.html
- https://nvd.nist.gov/vuln/detail/CVE-2021-32810
- https://avd.aliyun.com/detail?id=AVD-2021-32810
- https://www.cvedetails.com/version/908657/Crossbeam-Project-Crossbeam--.html
- https://rustmagazine.github.io/rust_magazine_2021/chapter_9/rust-security-part3.html
- https://github.com/crossbeam-rs/crossbeam/issues
- https://bugzilla.redhat.com/show_bug.cgi?id=2358890
---

# Crossbeam 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1iqFYwKdOs93Km5NsyLc3h-hKzs48NmOzyMKkvyqEECz_A5L2Ki3xzfU7W_l8GqzZLd0wXXErG0eBZGSNA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Crossbeam
- **收录日期**：2025-05-17
- **PoC 状态**：Not yet public

## 描述

Crossbeam是Crossbeam开源的一个应用于并发编程的工具。 Crossbeam存在资源管理错误漏洞，该漏洞源于Channel类型的Drop方法存在竞争条件，可能导致双重释放和内存损坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2020-35904
- https://nvd.nist.gov/vuln/detail/CVE-2025-4574
- https://github.com/crossbeam-rs/crossbeam/pull/1187
- https://rustsec.org/advisories/RUSTSEC-2025-0024.html
- https://nvd.nist.gov/vuln/detail/CVE-2021-32810
- https://avd.aliyun.com/detail?id=AVD-2021-32810
- https://www.cvedetails.com/version/908657/Crossbeam-Project-Crossbeam--.html
- https://rustmagazine.github.io/rust_magazine_2021/chapter_9/rust-security-part3.html
- https://github.com/crossbeam-rs/crossbeam/issues
- https://bugzilla.redhat.com/show_bug.cgi?id=2358890
