---
title: Samba 'Perl-Based DCE/RPC IDL'编译器远程代码执行漏洞
cve: ''
severity: 严重
type: 整数溢出
vendor: ''
product: Samba
published: '2012-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oBcvw4Q0WSq8ALONVYykPneAdjPLkTueyVVdDTIG7i4wM37slH3zFn_Ig4SnfNHN5pM0aiAAH46SS14G0iTcQRazSj67ahQi-2SRt_40h2JAr-irrk_TGKE1
references:
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2012-1182
- https://avd.aliyun.com/detail?id=AVD-2012-1182
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=26811
- https://vuldb.com/vuln/5285
- https://nvd.nist.gov/vuln/detail/CVE-2012-1182
- https://wiki.samba.org/index.php/PIDL
- https://zone.ci/e/search/result/index.php?page=599&searchid=109
---

# Samba 'Perl-Based DCE/RPC IDL'编译器远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oBcvw4Q0WSq8ALONVYykPneAdjPLkTueyVVdDTIG7i4wM37slH3zFn_Ig4SnfNHN5pM0aiAAH46SS14G0iTcQRazSj67ahQi-2SRt_40h2JAr-irrk_TGKE1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：整数溢出
- **影响产品**：Samba
- **收录日期**：2012-04-11
- **PoC 状态**：Not yet public

## 描述

Samba是一款实现SMB协议、跨平台进行文件共享和打印共享服务的程序。用于生成Samba RPC代码的代码生成器包含一个错误，可会导致生成的代码包含一个安全缺陷。此生成的代码用于控制RPC调用的解码和编码(marshalling and unmarshalling)。此缺陷是由于对包含分配数组长度的变量与为数据分配内存的变量检查不一致造成的，这两个变量都可以由连接的客户端控制，通过提交特制的RPC调用可以root用户上下文执行任意代码。此漏洞不需要通过验证即可利用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2012-1182
- https://avd.aliyun.com/detail?id=AVD-2012-1182
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=26811
- https://vuldb.com/vuln/5285
- https://nvd.nist.gov/vuln/detail/CVE-2012-1182
- https://wiki.samba.org/index.php/PIDL
- https://zone.ci/e/search/result/index.php?page=599&searchid=109
