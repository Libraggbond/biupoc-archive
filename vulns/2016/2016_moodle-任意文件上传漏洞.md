---
title: Moodle 任意文件上传漏洞
cve: ''
severity: 高危
type: 其他
vendor: moodle
product: Moodle
published: '2016-11-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U1lQmi_Q3zuc_OoHS5ZU1UXzGXWlY-1HSMkMi9FeZmtycLxNcohVufsnPYhImQ4ZWVlH_dWAygsiHg
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-10744
- https://gist.github.com/tehseensagar/6d68c1f3c844afba30750ff899ad6fea
- https://www.exploit-db.com/exploits/49114
- https://www.rapid7.com/db/vulnerabilities/moodle-cve-2016-9187/
- https://cloud.tencent.com/developer/article/2359300
- https://ti.dbappsecurity.com.cn/info/7237
- https://zhi.oscs1024.com/29948.html
- https://www.tenablecloud.cn/plugins/was/113624
- https://www.acunetix.com/vulnerabilities/web/moodle-unrestricted-upload-of-file-with-dangerous-type-vulnerability-cve-2016-9186/
- https://bugzilla.redhat.com/show_bug.cgi?id=2440901
---

# Moodle 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U1lQmi_Q3zuc_OoHS5ZU1UXzGXWlY-1HSMkMi9FeZmtycLxNcohVufsnPYhImQ4ZWVlH_dWAygsiHg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Moodle
- **收录日期**：2016-11-04
- **PoC 状态**：Not yet public

## 描述

Moodle是澳大利亚马丁-多基马（Martin Dougiamas）博士开发的一套免费、开源的电子学习软件平台，也称课程管理系统、学习管理系统或虚拟学习环境。 Moodle 3.1.2版本中的legacy course文件和file manager模块中存在任意文件上传漏洞。远程攻击者可通过上传可执行扩展的文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2016-10744
- https://gist.github.com/tehseensagar/6d68c1f3c844afba30750ff899ad6fea
- https://www.exploit-db.com/exploits/49114
- https://www.rapid7.com/db/vulnerabilities/moodle-cve-2016-9187/
- https://cloud.tencent.com/developer/article/2359300
- https://ti.dbappsecurity.com.cn/info/7237
- https://zhi.oscs1024.com/29948.html
- https://www.tenablecloud.cn/plugins/was/113624
- https://www.acunetix.com/vulnerabilities/web/moodle-unrestricted-upload-of-file-with-dangerous-type-vulnerability-cve-2016-9186/
- https://bugzilla.redhat.com/show_bug.cgi?id=2440901
