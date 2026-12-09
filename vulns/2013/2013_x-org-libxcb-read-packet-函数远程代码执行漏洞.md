---
title: X.Org libxcb ‘read_packet()’函数远程代码执行漏洞
cve: ''
severity: 中危
type: 整数溢出
vendor: ''
product: X.Org libxcb
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MNKeVflrDN2Up7v7438_1eX3n-Lhux4eCnqsjszLhxkciBwsn08UGk5bxpNudY83Q8-uzy02J1isxofgAq4X15S3WAods6B6OXiR7V9XxrD7FQzGNgRpQtg
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-06114
- https://avd.aliyun.com/detail?id=AVD-2013-2064
- https://www.nsfocus.net/vulndb/23754
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2013-2064
- https://nvd.nist.gov/vuln/detail/CVE-2013-2064
- https://lists.x.org/archives/xorg-announce/2013-May/002230.html
- https://xcb.freedesktop.org/
- https://www.suse.com/support/update/announcement/2013/suse-su-20131096-1.html
- http://202.112.51.190:8080/vulns/4?related=VHN-62003
---

# X.Org libxcb ‘read_packet()’函数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MNKeVflrDN2Up7v7438_1eX3n-Lhux4eCnqsjszLhxkciBwsn08UGk5bxpNudY83Q8-uzy02J1isxofgAq4X15S3WAods6B6OXiR7V9XxrD7FQzGNgRpQtg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：整数溢出
- **影响产品**：X.Org libxcb
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

libxcb是X.Org软件基金会运作的一个提供X Window系统协议的接口。 X.org libxcb 1.9及更早版本中存在整数溢出漏洞。具有X servers权限的攻击者可通过与read_packet函数有关的向量，利用该漏洞触发内存不足的分配和缓冲区溢出。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2013-06114
- https://avd.aliyun.com/detail?id=AVD-2013-2064
- https://www.nsfocus.net/vulndb/23754
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2013-2064
- https://nvd.nist.gov/vuln/detail/CVE-2013-2064
- https://lists.x.org/archives/xorg-announce/2013-May/002230.html
- https://xcb.freedesktop.org/
- https://www.suse.com/support/update/announcement/2013/suse-su-20131096-1.html
- http://202.112.51.190:8080/vulns/4?related=VHN-62003
