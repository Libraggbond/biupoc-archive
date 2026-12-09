---
title: Microsoft OneNote 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft OneNote
published: '2014-08-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ia-pbiVcshL6p_BrU0gGl7to8ltVbfp9VxJEzi59Fviw-09qs9kufaWnai54f3xUXOe74NnnXe1Kq7uHoYshahzIwN0f
references:
- https://www.sentinelone.com/vulnerability-database/cve-2025-21402/
- https://nvd.nist.gov/vuln/detail/CVE-2025-21402
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2014/ms14-048
- https://www.hkcert.org/security-bulletin/microsoft-onenote-remote-code-execution-vulnerability
- https://www.tenable.com/plugins/nessus/77166
- https://github.com/advisories/GHSA-hf5r-fmgp-v332
- http://www.sxxdckj.com/cms/a/Microsoft-Office-OneNote-yuan-cheng-dai-ma-zhi-xing-lou-dong.html
- https://www.cnvd.org.cn/patchInfo/show/662701
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2014/ms14-048
- https://avd.aliyun.com/detail?id=AVD-2014-2815
---

# Microsoft OneNote 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ia-pbiVcshL6p_BrU0gGl7to8ltVbfp9VxJEzi59Fviw-09qs9kufaWnai54f3xUXOe74NnnXe1Kq7uHoYshahzIwN0f) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft OneNote
- **收录日期**：2014-08-13
- **PoC 状态**：Not yet public

## 描述

Microsoft OneNote是美国微软（Microsoft）公司的一套应用于便携式计算机、台式计算机或Tablet PC上的便笺应用，它能够更快地撷取文字、图像、视讯/音讯笔记及搜寻笔记。 Microsoft OneNote 2007 SP3版本分析特制文件的方式中存在远程执行代码漏洞。成功利用此漏洞的攻击者可以在当前用户的上下文中运行任意代码。如果当前用户使用管理用户权限登录，攻击者便可完全控制受影响的系统。攻击者可随后安装程序；查看、更改或删除数据；或者创建拥有完全用户权限的新帐户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2025-21402/
- https://nvd.nist.gov/vuln/detail/CVE-2025-21402
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2014/ms14-048
- https://www.hkcert.org/security-bulletin/microsoft-onenote-remote-code-execution-vulnerability
- https://www.tenable.com/plugins/nessus/77166
- https://github.com/advisories/GHSA-hf5r-fmgp-v332
- http://www.sxxdckj.com/cms/a/Microsoft-Office-OneNote-yuan-cheng-dai-ma-zhi-xing-lou-dong.html
- https://www.cnvd.org.cn/patchInfo/show/662701
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2014/ms14-048
- https://avd.aliyun.com/detail?id=AVD-2014-2815
