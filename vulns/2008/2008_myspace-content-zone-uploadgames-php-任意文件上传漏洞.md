---
title: MySpace Content Zone 'uploadgames.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: MySpace
published: '2008-01-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-0eXITQVQwd06e2lOKJlinoK7y1ClOhF7ATr3EaOjwYyWPny4qvoCo4rdo0eGu9IR31nDtzF6TYYdCbf-AEh2g6NXfhgbVsclUphNxHzp1JtBEDkEdAbqjLO
references:
- https://www.exploit-db.com/exploits/4741
- https://nvd.nist.gov/vuln/detail/CVE-2007-6668
- https://cve.imfht.com/detail/CVE-2007-6668
- https://cve.imfht.com/detail/CVE-2007-6668?lang=en
- https://avd.aliyun.com/detail?id=AVD-2007-6668
- https://www.wafai.cn/vulnerabilities/CVE-2007-6668
- https://zone.ci/e/search/result/index.php?page=14&searchid=107
---

# MySpace Content Zone 'uploadgames.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-0eXITQVQwd06e2lOKJlinoK7y1ClOhF7ATr3EaOjwYyWPny4qvoCo4rdo0eGu9IR31nDtzF6TYYdCbf-AEh2g6NXfhgbVsclUphNxHzp1JtBEDkEdAbqjLO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：MySpace
- **收录日期**：2008-01-08
- **PoC 状态**：Not yet public

## 描述

在MySpace Content Zone (MCZ) 3.x中的admin/uploadgames.php不要求管理权限，这会允许远程攻击者无限制上传文件，例如(１)a .php文件(２)a .php%00.jpeg文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/4741
- https://nvd.nist.gov/vuln/detail/CVE-2007-6668
- https://cve.imfht.com/detail/CVE-2007-6668
- https://cve.imfht.com/detail/CVE-2007-6668?lang=en
- https://avd.aliyun.com/detail?id=AVD-2007-6668
- https://www.wafai.cn/vulnerabilities/CVE-2007-6668
- https://zone.ci/e/search/result/index.php?page=14&searchid=107
