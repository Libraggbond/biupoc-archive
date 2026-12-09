---
title: netOffice Dwins 'includes/library.php' 权限绕过漏洞和任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: netOffice Dwins
published: '2008-05-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QMnqNR9V1uFZmVJ98Cc9ZQzOAuzy9BJW56AkKxX-ZS4i8SUd1kO3SKLL8YzAKp7COpHpE9LvYbH4BuJ8UIqjEJkLS1WvnzYV_d0wpHUL7tytg0E8DuJ-Nae7Wb309SEm6-PVTA4KEtV9hY4
references:
- https://app.opencve.io/cve/?vendor=netoffice&product=dwins
- https://www.exploit-db.com/exploits/22590
- https://www.tenable.com/cve/CVE-2008-2044
- https://cxsecurity.com/issue/WLB-2008050034
- https://avd.aquasec.com/nvd/2008/cve-2008-2044/
- https://app.opencve.io/cve/?vendor=netoffice
---

# netOffice Dwins 'includes/library.php' 权限绕过漏洞和任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QMnqNR9V1uFZmVJ98Cc9ZQzOAuzy9BJW56AkKxX-ZS4i8SUd1kO3SKLL8YzAKp7COpHpE9LvYbH4BuJ8UIqjEJkLS1WvnzYV_d0wpHUL7tytg0E8DuJ-Nae7Wb309SEm6-PVTA4KEtV9hY4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：netOffice Dwins
- **收录日期**：2008-05-02
- **PoC 状态**：Not yet public

## 描述

netOffice Dwins 1.3 p2中的includes/library.php 用demoSession 变量与 'true' string literal 而不是true boolean literal进行匹配，这会导致远程攻击者通过把该变量值设置为1来绕过权限并执行任意代码，例如，通过对projects_site/uploadfile.php的一个添加操作来上传一个PHP脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://app.opencve.io/cve/?vendor=netoffice&product=dwins
- https://www.exploit-db.com/exploits/22590
- https://www.tenable.com/cve/CVE-2008-2044
- https://cxsecurity.com/issue/WLB-2008050034
- https://avd.aquasec.com/nvd/2008/cve-2008-2044/
- https://app.opencve.io/cve/?vendor=netoffice
