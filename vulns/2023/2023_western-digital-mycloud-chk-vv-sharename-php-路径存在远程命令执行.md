---
title: Western Digital MyCloud /chk_vv_sharename.php 路径存在远程命令执行
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Western Digital MyCloud
published: '2023-03-27 17:41:07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YIpCCePCxHbxOo_mUo61enStqUcYyPQm0_K8FasWGK6ttRw1RghzZDZBlyLeCauh_w__IYqGo9IY9JVNl5R3LZTElRf9LcJHGJ4vMCpSbErPDSGSL7t7rQlQOlsPG9lE350quO3dBw
references:
- https://www.securify.nl/advisory/western-digital-my-cloud-vulnerable-to-multiple-command-injection-vulnerabilities/
- https://mrxn.net/jswz/Western-Digital-My-Cloud-NAS-chk_vv_sharename-rce.html
- https://ddpoc.com/DVB-2025-9265.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://security.szurek.pl/en/wd-my-cloud-mirror-211153-rce-and-authentication-bypass/
- https://cn-sec.com/archives/4444791.html
- https://www.bleepingcomputer.com/news/security/critical-wd-my-cloud-bug-allows-remote-command-injection/
- https://nvd.nist.gov/vuln/detail/CVE-2025-30247
---

# Western Digital MyCloud /chk_vv_sharename.php 路径存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YIpCCePCxHbxOo_mUo61enStqUcYyPQm0_K8FasWGK6ttRw1RghzZDZBlyLeCauh_w__IYqGo9IY9JVNl5R3LZTElRf9LcJHGJ4vMCpSbErPDSGSL7t7rQlQOlsPG9lE350quO3dBw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Western Digital MyCloud
- **收录日期**：2023-03-27 17:41:07
- **PoC 状态**：Not yet public

## 描述

Western Digital MyCloud是个人云存储设备，将存储设备连接到现有的网络上来提供数据和文件服务。Western Digital My Cloud的/web/php/chk_vv_sharename.php文件vv_sharename参数存在命令注入漏洞，可使攻击者获取设备的管理员权限，攻陷设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.securify.nl/advisory/western-digital-my-cloud-vulnerable-to-multiple-command-injection-vulnerabilities/
- https://mrxn.net/jswz/Western-Digital-My-Cloud-NAS-chk_vv_sharename-rce.html
- https://ddpoc.com/DVB-2025-9265.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://security.szurek.pl/en/wd-my-cloud-mirror-211153-rce-and-authentication-bypass/
- https://cn-sec.com/archives/4444791.html
- https://www.bleepingcomputer.com/news/security/critical-wd-my-cloud-bug-allows-remote-command-injection/
- https://nvd.nist.gov/vuln/detail/CVE-2025-30247
