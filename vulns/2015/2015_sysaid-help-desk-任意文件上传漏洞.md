---
title: SysAid Help Desk 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: sysaid
product: SysAid
published: '2015-06-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vFPiNtlB1ijC5CDWZAmYYIYaSBlfUvhIhlDi-KERJYxvVPuqc1OB9qLNtEbWm-nVx34qcDt_FXBRwLIoLsX-GUxr2rA
references:
- https://stack.chaitin.com/techblog/detail/248
- https://avd.aliyun.com/detail?id=AVD-2015-2994
- https://zhuanlan.zhihu.com/p/668270106
- https://cn-sec.com/archives/2231445.html
- https://mdr.skyeye.qianxin.com/forum/share/2577
- https://www.exploit-db.com/exploits/41691
- https://nvd.nist.gov/vuln/detail/CVE-2015-2994
- https://www.sysaid.com/blog/service-desk/on-premise-software-security-vulnerability-notification
- https://github.com/W01fh4cker/CVE-2023-47246-EXP
- https://nvd.nist.gov/vuln/detail/CVE-2023-47246
- https://www.runzero.com/blog/sysaid-instances/
- https://www.huntress.com/blog/critical-vulnerability-sysaid-cve-2023-47246
- https://www.invicti.com/web-application-vulnerabilities/sysaid-on-premise-rce-cve-2023-47246
- https://cve.imfht.com/detail/CVE-2015-2994
---

# SysAid Help Desk 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vFPiNtlB1ijC5CDWZAmYYIYaSBlfUvhIhlDi-KERJYxvVPuqc1OB9qLNtEbWm-nVx34qcDt_FXBRwLIoLsX-GUxr2rA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：SysAid
- **收录日期**：2015-06-08
- **PoC 状态**：Not yet public

## 描述

SysAid Help Desk是美国SysAid公司的一套基于Web的IT管理软件。该软件支持流程自动化、资产管理和任务管理等。 SysAid Help Desk 15.2之前版本的ChangePhoto.jsp脚本中存在任意文件上传漏洞。远程攻击者可通过上传带有.jsp扩展的文件，并发送直接的请求访问该文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/techblog/detail/248
- https://avd.aliyun.com/detail?id=AVD-2015-2994
- https://zhuanlan.zhihu.com/p/668270106
- https://cn-sec.com/archives/2231445.html
- https://mdr.skyeye.qianxin.com/forum/share/2577
- https://www.exploit-db.com/exploits/41691
- https://nvd.nist.gov/vuln/detail/CVE-2015-2994
- https://www.sysaid.com/blog/service-desk/on-premise-software-security-vulnerability-notification
- https://github.com/W01fh4cker/CVE-2023-47246-EXP
- https://nvd.nist.gov/vuln/detail/CVE-2023-47246
- https://www.runzero.com/blog/sysaid-instances/
- https://www.huntress.com/blog/critical-vulnerability-sysaid-cve-2023-47246
- https://www.invicti.com/web-application-vulnerabilities/sysaid-on-premise-rce-cve-2023-47246
- https://cve.imfht.com/detail/CVE-2015-2994
