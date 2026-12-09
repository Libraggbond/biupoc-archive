---
title: Artifex Ghostscript无限递归调用远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Ghost
published: '2010-05-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JA0HTPpD-q7RbrycmKTgf3-Rz_Z7yitqEdFPkodHd69-kNevC5PGk0DVdu0VmQ52LfAxAMHSlXzPtG6J2L60en4opUOLu7cKl3Q_vSU-IU_adtiYM0_urQ
references:
- https://avd.aliyun.com/detail?id=AVD-2025-27837
- https://nvd.nist.gov/vuln/detail/CVE-2025-27834
- https://www.cnblogs.com/wushangguo/p/9523130.html
- https://blog.csdn.net/murphysec/article/details/130227359
- https://www.ksyun.com/cms/notice/82.html
- https://www.secrss.com/articles/6604
- https://avd.aliyun.com/detail?id=AVD-2023-36664
- https://www.anquanke.com/post/id/157380
- https://codeanlabs.com/2024/07/cve-2024-29510-ghostscript-format-string-exploitation/
- https://www.bleepingcomputer.com/news/security/rce-bug-in-widely-used-ghostscript-library-now-exploited-in-attacks/
- https://nvd.nist.gov/vuln/detail/CVE-2024-29510
- https://ghostscript.com/blog/CVE-2021-3781.html
---

# Artifex Ghostscript无限递归调用远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JA0HTPpD-q7RbrycmKTgf3-Rz_Z7yitqEdFPkodHd69-kNevC5PGk0DVdu0VmQ52LfAxAMHSlXzPtG6J2L60en4opUOLu7cKl3Q_vSU-IU_adtiYM0_urQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Ghost
- **收录日期**：2010-05-20
- **PoC 状态**：Not yet public

## 描述

Ghostscript是用于显示PostScript文件或向非PostScript打印机打印这些文件的程序。 Ghostscript存在漏洞，攻击者可以通过包含无限递归程序调用的PostScript文件执行任意代码，破坏解析器堆栈的内存。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-27837
- https://nvd.nist.gov/vuln/detail/CVE-2025-27834
- https://www.cnblogs.com/wushangguo/p/9523130.html
- https://blog.csdn.net/murphysec/article/details/130227359
- https://www.ksyun.com/cms/notice/82.html
- https://www.secrss.com/articles/6604
- https://avd.aliyun.com/detail?id=AVD-2023-36664
- https://www.anquanke.com/post/id/157380
- https://codeanlabs.com/2024/07/cve-2024-29510-ghostscript-format-string-exploitation/
- https://www.bleepingcomputer.com/news/security/rce-bug-in-widely-used-ghostscript-library-now-exploited-in-attacks/
- https://nvd.nist.gov/vuln/detail/CVE-2024-29510
- https://ghostscript.com/blog/CVE-2021-3781.html
