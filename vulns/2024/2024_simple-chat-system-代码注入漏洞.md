---
title: Simple Chat System 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: Simple Chat System
published: '2024-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lYrqoiphpOfdu8HFPvd9qJIIlkbMOtsEyx8R8dobSdNqlWpREvnpr8Y9gTyAum88NPYOwBdUp6jtpAQBSnJHlg
references:
- https://www.knowsafe.com/ti/info/0/992183
- https://nvd.nist.gov/vuln/detail/CVE-2024-13019
- https://vuldb.com/?id.361915
- https://app.opencve.io/cve/?vendor=simple_chat_system_project
- https://github.com/Curious-L/-/issues/1
- https://vuldb.com/?submit.471644
- https://cve.imfht.com/detail/CVE-2024-13039
- https://www.exploit-db.com/exploits/45684
---

# Simple Chat System 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lYrqoiphpOfdu8HFPvd9qJIIlkbMOtsEyx8R8dobSdNqlWpREvnpr8Y9gTyAum88NPYOwBdUp6jtpAQBSnJHlg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Simple Chat System
- **收录日期**：2024-12-31
- **PoC 状态**：Not yet public

## 描述

Simple Chat System是nurhodelta_17个人开发者的一个简单聊天系统。 Simple Chat System 1.0版本存在代码注入漏洞，该漏洞源于/admin/update_room.php文件的name参数包含一个跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/992183
- https://nvd.nist.gov/vuln/detail/CVE-2024-13019
- https://vuldb.com/?id.361915
- https://app.opencve.io/cve/?vendor=simple_chat_system_project
- https://github.com/Curious-L/-/issues/1
- https://vuldb.com/?submit.471644
- https://cve.imfht.com/detail/CVE-2024-13039
- https://www.exploit-db.com/exploits/45684
