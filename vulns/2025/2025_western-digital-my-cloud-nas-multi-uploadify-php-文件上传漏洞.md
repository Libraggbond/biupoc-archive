---
title: Western Digital My Cloud NAS multi_uploadify.php 文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: ''
product: Western Digital My Cloud NAS
published: '2025-06-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QA189qxMLtMxo6gCG1YBcKBfNWsHbq1byLOwTujicBolq6Iviwx46-bRwQhoxL_pj4kWMdiBF6E8cdqwzN7g3hcsC4FoYG5-2O3MsBgAk5O0ZmeCbGEY1Weuz19vWQ
references:
- https://cloud.tencent.com/developer/article/1043712
- https://www.tenablecloud.cn/plugins/nessus/105732
- https://jiwo.org/ken/detail.php?id=1183
- https://www.anquanke.com/post/id/93963
- https://www.secrss.com/articles/131
- https://www.rapid7.com/db/modules/exploit/linux/http/wd_mycloud_multiupload_upload/
- https://nvd.nist.gov/vuln/detail/CVE-2017-17560
- https://www.exploit-db.com/exploits/43356
- https://thehackernews.com/2018/01/western-digital-mycloud.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://mrxn.net/jswz/Western-Digital-My-Cloud-NAS-multi_uploadify-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.cvedetails.com/cve/CVE-2017-17560/
---

# Western Digital My Cloud NAS multi_uploadify.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QA189qxMLtMxo6gCG1YBcKBfNWsHbq1byLOwTujicBolq6Iviwx46-bRwQhoxL_pj4kWMdiBF6E8cdqwzN7g3hcsC4FoYG5-2O3MsBgAk5O0ZmeCbGEY1Weuz19vWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：Western Digital My Cloud NAS
- **收录日期**：2025-06-08
- **PoC 状态**：Not yet public

## 描述

Western Digital My Cloud NAS是美国西部数据（WesternDigital）公司的一款应用广泛的网络连接云存储设备，可用于托管文件，并自动备份和同步该文件与各种云和基于Web的服务。Western Digital MyCloud NAS multi_uploadify.php 接口存在任意文件上传漏洞，允许未经身份验证的攻击者上传恶意代码，植入后门，获取服务器权限，并控制整个Web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/1043712
- https://www.tenablecloud.cn/plugins/nessus/105732
- https://jiwo.org/ken/detail.php?id=1183
- https://www.anquanke.com/post/id/93963
- https://www.secrss.com/articles/131
- https://www.rapid7.com/db/modules/exploit/linux/http/wd_mycloud_multiupload_upload/
- https://nvd.nist.gov/vuln/detail/CVE-2017-17560
- https://www.exploit-db.com/exploits/43356
- https://thehackernews.com/2018/01/western-digital-mycloud.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://mrxn.net/jswz/Western-Digital-My-Cloud-NAS-multi_uploadify-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.cvedetails.com/cve/CVE-2017-17560/
