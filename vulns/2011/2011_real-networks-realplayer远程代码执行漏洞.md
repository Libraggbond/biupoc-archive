---
title: Real Networks RealPlayer远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: RealPlayer
published: '2011-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/j4dE1vIm0-0KC7eazFmMGAXhDEtu1DOkYlNAOdzZSfGMXUjdmVdmsqQAdQoNY-9U8EtZhGcYR9kddZw3rsqQ6WgTTCYYZzDmxA
references:
- https://zone.ci/aliyun/ali_nvd/210414.html
- https://www.ruijie.com.cn/cp/xw-cp-aq-ipswxbk/18142
- https://learn.microsoft.com/zh-cn/security-updates/vulnerabilityresearchadvisories/2011/msvr11-003
- https://avd.aliyun.com/detail?id=AVD-2011-2949
- https://qkl.seebug.org/vuldb/ssvid-20991
- https://www.tenablecloud.cn/plugins/nessus/57863
- https://zone.ci/aliyun/ali_nvd/215230.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-3313
- https://www.hkcert.org/tc/security-bulletin/realnetworks-realplayer-multiple-code-execution-vulnerabilities
- https://qkl.seebug.org/vuldb/ssvid-30095
- https://www.linuxidc.com/Linux/2013-08/89397.htm
- https://avd.aliyun.com/detail?id=AVD-2010-4397
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=26401
- https://www.zerodayinitiative.com/advisories/ZDI-12-183/
- https://www.exploit-db.com/exploits/50953
- https://www.sonicwall.com/blog/realnetworks-realplayer-code-execution-vulnerability-jan-25-2011
- https://www.cybersecurity-help.cz/vdb/SB2007101701
- https://www.tenablecloud.cn/plugins/nessus/71772
- https://www.zdnet.com/article/realplayer-haunted-by-11-critical-vulnerabilities/
- https://www.exploit-db.com/exploits/15991
---

# Real Networks RealPlayer远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/j4dE1vIm0-0KC7eazFmMGAXhDEtu1DOkYlNAOdzZSfGMXUjdmVdmsqQAdQoNY-9U8EtZhGcYR9kddZw3rsqQ6WgTTCYYZzDmxA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：RealPlayer
- **收录日期**：2011-02-22
- **PoC 状态**：Not yet public

## 描述

RealPlayer是一款流行的多媒体播放器。 RealPlayer的"OpenURLinPlayerBrowser"方法在实现上存在远程代码执行漏洞，远程攻击者可利用此漏洞在受影响浏览器中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/210414.html
- https://www.ruijie.com.cn/cp/xw-cp-aq-ipswxbk/18142
- https://learn.microsoft.com/zh-cn/security-updates/vulnerabilityresearchadvisories/2011/msvr11-003
- https://avd.aliyun.com/detail?id=AVD-2011-2949
- https://qkl.seebug.org/vuldb/ssvid-20991
- https://www.tenablecloud.cn/plugins/nessus/57863
- https://zone.ci/aliyun/ali_nvd/215230.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-3313
- https://www.hkcert.org/tc/security-bulletin/realnetworks-realplayer-multiple-code-execution-vulnerabilities
- https://qkl.seebug.org/vuldb/ssvid-30095
- https://www.linuxidc.com/Linux/2013-08/89397.htm
- https://avd.aliyun.com/detail?id=AVD-2010-4397
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=26401
- https://www.zerodayinitiative.com/advisories/ZDI-12-183/
- https://www.exploit-db.com/exploits/50953
- https://www.sonicwall.com/blog/realnetworks-realplayer-code-execution-vulnerability-jan-25-2011
- https://www.cybersecurity-help.cz/vdb/SB2007101701
- https://www.tenablecloud.cn/plugins/nessus/71772
- https://www.zdnet.com/article/realplayer-haunted-by-11-critical-vulnerabilities/
- https://www.exploit-db.com/exploits/15991
