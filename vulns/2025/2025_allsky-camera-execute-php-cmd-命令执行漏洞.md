---
title: Allsky Camera /execute.php cmd 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: Allsky Camera
published: '2025-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hziG5PHGq-WCpS-jmBv3VvcxfZTg0PjCdD4MRScslR9rElHIlBuhPilLN_cLimxjcGCgjxs-uaJcZWYV-tSuOAF5CemWbxKJ-8Kbwg
references:
- https://sec.vnpt.vn/2025/12/CVE-2025-63414-REMOTE-CODE-EXECUTION-IN-ALLSKY-WEBUI-DUE-TO-IMPROPER-COMMAND-VALIDATION
- https://vulners.com/cve/CVE-2025-63414
- https://jvndb.jvn.jp/ja/contents/2025/JVNDB-2025-023491.html
- https://cve.imfht.com/detail/CVE-2025-63414?lang=en
- https://cve.scap.org.cn/vulnerability/VHN-346828
- https://www.linkedin.com/pulse/cve-2025-63414-remote-code-execution-allsky-webui-due-ufebc
- https://avd.aliyun.com/detail?id=AVD-2025-63414
- https://github.com/AllskyTeam/allsky/blob/master/html/execute.php
- https://nvd.nist.gov/vuln/detail/CVE-2025-63414
---

# Allsky Camera /execute.php cmd 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hziG5PHGq-WCpS-jmBv3VvcxfZTg0PjCdD4MRScslR9rElHIlBuhPilLN_cLimxjcGCgjxs-uaJcZWYV-tSuOAF5CemWbxKJ-8Kbwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：Allsky Camera
- **收录日期**：2025-12-19
- **PoC 状态**：Not yet public

## 描述

Allsky WebUI 版本 v2024.12.06_06 中的路径遍历漏洞允许未经身份验证的远程攻击者实现任意命令执行。通过向 /html/execute.php 端点发送精心构造的 HTTP 请求，并在 cmd 参数中携带恶意载荷，攻击者可以在底层操作系统上执行任意命令，从而导致完全的远程代码执行（RCE）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.vnpt.vn/2025/12/CVE-2025-63414-REMOTE-CODE-EXECUTION-IN-ALLSKY-WEBUI-DUE-TO-IMPROPER-COMMAND-VALIDATION
- https://vulners.com/cve/CVE-2025-63414
- https://jvndb.jvn.jp/ja/contents/2025/JVNDB-2025-023491.html
- https://cve.imfht.com/detail/CVE-2025-63414?lang=en
- https://cve.scap.org.cn/vulnerability/VHN-346828
- https://www.linkedin.com/pulse/cve-2025-63414-remote-code-execution-allsky-webui-due-ufebc
- https://avd.aliyun.com/detail?id=AVD-2025-63414
- https://github.com/AllskyTeam/allsky/blob/master/html/execute.php
- https://nvd.nist.gov/vuln/detail/CVE-2025-63414
