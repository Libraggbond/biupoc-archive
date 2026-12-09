---
title: QEMU‘hw/scsi/esp.c’远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: QEMU
published: '2016-09-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LAFeMGhIKmSo17DioCl9bRiTgG6Dr8EIX7N8doMkQWTM1THG8YQHprzR7oVoAx0o5XtEdG90jI40RgBgw-uaMe7iCz0_iRrCdcY
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-24474
- https://nvd.nist.gov/vuln/detail/CVE-2016-4439
- https://cve.imfht.com/detail/CVE-2016-6351
- https://www.cnblogs.com/mrhonest/p/10910439.html
- https://bugzilla.redhat.com/show_bug.cgi?id=1337502
- https://seclists.org/oss-sec/2016/q2/505
- https://vuldb.com/vuln/87560
- https://nvd.nist.gov/vuln/detail/CVE-2016-5238
- https://lists.gnu.org/archive/html/qemu-devel/2021-03/msg05248.html
- https://zone.ci/aliyun/ali_nvd/160613.html
---

# QEMU‘hw/scsi/esp.c’远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LAFeMGhIKmSo17DioCl9bRiTgG6Dr8EIX7N8doMkQWTM1THG8YQHprzR7oVoAx0o5XtEdG90jI40RgBgw-uaMe7iCz0_iRrCdcY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：QEMU
- **收录日期**：2016-09-08
- **PoC 状态**：Not yet public

## 描述

QEMU（又名Quick Emulator）是法国程序员法布里斯-贝拉（Fabrice Bellard）所研发的一套模拟处理器软件。该软件具有速度快、跨平台等特点。 QEMU中的hw/scsi/esp.c文件中的‘esp_do_dma’函数存在安全漏洞。当建立与ESP/NCR53C9x控制器模拟支持时，本地攻击者可用该漏洞造成拒绝服务（越边界写入和QEMU进程崩溃），或在QEMU主机上在执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-24474
- https://nvd.nist.gov/vuln/detail/CVE-2016-4439
- https://cve.imfht.com/detail/CVE-2016-6351
- https://www.cnblogs.com/mrhonest/p/10910439.html
- https://bugzilla.redhat.com/show_bug.cgi?id=1337502
- https://seclists.org/oss-sec/2016/q2/505
- https://vuldb.com/vuln/87560
- https://nvd.nist.gov/vuln/detail/CVE-2016-5238
- https://lists.gnu.org/archive/html/qemu-devel/2021-03/msg05248.html
- https://zone.ci/aliyun/ali_nvd/160613.html
