---
title: AlilG Application AliBoard 'usercp.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: AlilG Application AliBoard
published: '2009-08-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wxi1gg8BjjfWUFfDpZ2ijlt1dYdPWNGYYgirbvXsTi3dsUZNGQOlr6RrpGGoVxS0Lqvdv3zJvJUdlFs2M36tBxu7_CL2GDcPbjrgo12Gy6q0pOHEGr7j1vWw
references:
- https://exchange.xforce.ibmcloud.com/vulnerabilities/40276
- https://www.cve.org/CVERecord?id=CVE-2008-7029
- https://www.threatquarters.com/cves/CVE-2008-7029
- https://cve.imfht.com/detail/CVE-2008-7029?lang=en
- https://www.wafai.cn/vulnerabilities/CVE-2008-7029
---

# AlilG Application AliBoard 'usercp.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wxi1gg8BjjfWUFfDpZ2ijlt1dYdPWNGYYgirbvXsTi3dsUZNGQOlr6RrpGGoVxS0Lqvdv3zJvJUdlFs2M36tBxu7_CL2GDcPbjrgo12Gy6q0pOHEGr7j1vWw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：AlilG Application AliBoard
- **收录日期**：2009-08-24
- **PoC 状态**：Not yet public

## 描述

AlilG Application AliBoard测试第二版中的usercp.php存在未限制文件上传漏洞。远程认证用户可以通过先上传一个带有可执行性扩展名的文件作为一个原始模型，然后再借助一个对uploads/avatars/中的文件的直接请求来访问它，从而实现任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://exchange.xforce.ibmcloud.com/vulnerabilities/40276
- https://www.cve.org/CVERecord?id=CVE-2008-7029
- https://www.threatquarters.com/cves/CVE-2008-7029
- https://cve.imfht.com/detail/CVE-2008-7029?lang=en
- https://www.wafai.cn/vulnerabilities/CVE-2008-7029
