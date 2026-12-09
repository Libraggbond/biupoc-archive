---
title: Debian openjdk-7 package 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: openjdk
published: '2015-11-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3Lc0_qJrRpGvbCjwUAuaILbZxnEEiWTBCekQJ7ahm5Ed9mXOAF11qfJtQzCTFSOztR8gnIdAJ_Fg4RNCQFVZ8d_qsOr9TzOLnKhWwA
references:
- https://www.debian.org/security/2015/dsa-3316
- https://linuxsecurity.com/advisories/debian/debian-dsa-2722-1-openjdk-7-security-update
- https://www.tenablecloud.cn/plugins/nessus/124777
- https://www.dptech.com/index.php?m=content&c=index&a=file_down&fileurl=/uploadfile/monthlyreport/%E8%BF%AA%E6%99%AE%E7%A7%91%E6%8A%802015%E5%B9%B411%E6%9C%88%E4%BF%A1%E6%81%AF%E5%AE%89%E5%85%A8%E7%A0%94%E7%A9%B6%E6%9C%88%E6%8A%A5.pdf
- https://www.debian.org/lts/security/dla-2128-1
- https://linuxsecurity.com/advisories/deblts/debian-lts-dla-1590-1-openjdk-7-security-update
- https://www.debian.org/security/2015/dsa-3144
- https://vuldb.com/?vendor.debian
- https://www.tenablecloud.cn/plugins/nessus/97105
- https://linuxsecurity.com/advisories/debian/debian-dsa-3401-1-openjdk-7-security-update
---

# Debian openjdk-7 package 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3Lc0_qJrRpGvbCjwUAuaILbZxnEEiWTBCekQJ7ahm5Ed9mXOAF11qfJtQzCTFSOztR8gnIdAJ_Fg4RNCQFVZ8d_qsOr9TzOLnKhWwA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：openjdk
- **收录日期**：2015-11-10
- **PoC 状态**：Not yet public

## 描述

Debian是Debian Project合作组织创建的以Linux或FreeBSD为内核的自由操作系统。Debian openjdk-7 package是其中的一个类似于Oracle JDK的开源实现包。 Debian openjdk-7 package 7u79-2.5.5-1~deb8u1版本的.desktop文件中存在安全漏洞，该漏洞源于程序中存在使用mime-support添加到/etc/mailcap URI中的MIME类型注册。远程攻击者可借助JAR文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.debian.org/security/2015/dsa-3316
- https://linuxsecurity.com/advisories/debian/debian-dsa-2722-1-openjdk-7-security-update
- https://www.tenablecloud.cn/plugins/nessus/124777
- https://www.dptech.com/index.php?m=content&c=index&a=file_down&fileurl=/uploadfile/monthlyreport/%E8%BF%AA%E6%99%AE%E7%A7%91%E6%8A%802015%E5%B9%B411%E6%9C%88%E4%BF%A1%E6%81%AF%E5%AE%89%E5%85%A8%E7%A0%94%E7%A9%B6%E6%9C%88%E6%8A%A5.pdf
- https://www.debian.org/lts/security/dla-2128-1
- https://linuxsecurity.com/advisories/deblts/debian-lts-dla-1590-1-openjdk-7-security-update
- https://www.debian.org/security/2015/dsa-3144
- https://vuldb.com/?vendor.debian
- https://www.tenablecloud.cn/plugins/nessus/97105
- https://linuxsecurity.com/advisories/debian/debian-dsa-3401-1-openjdk-7-security-update
