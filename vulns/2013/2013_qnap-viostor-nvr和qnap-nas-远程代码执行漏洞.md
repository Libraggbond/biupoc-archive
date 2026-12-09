---
title: QNAP VioStor NVR和QNAP NAS 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: QNAP VioStor NVR和QNAP NAS
published: '2013-06-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JMZ50oXVBHDp3e5TfOkP0PUmc9AhXXkhcOUdr_cT70V1W2pdAOy8BCFm0MKW_Nd3FmR_T2bbbQywR6kQmDDu6NNUY9pChvndReaF7A
references:
- https://www.qnap.com/en/security-advisory/qsa-23-48
- https://www.exploit-db.com/exploits/38550
- https://avd.aliyun.com/detail?id=AVD-2013-0143
- https://www.akamai.com/blog/security-research/qnap-viostor-zero-day-vulnerability-spreading-mirai-patched
- https://nvd.nist.gov/vuln/detail/CVE-2013-0143
- https://www.hkcert.org/tc/security-bulletin/qnap-nas-remote-code-execution-vulnerabilities_20220428
- https://www.bleepingcomputer.com/news/security/qnap-viostor-nvr-vulnerability-actively-exploited-by-malware-botnet/
- https://op-c.net/blog/vulnerability-in-qnap-viostor-nvr-cve-2023-47565/
- https://www.kb.cert.org/vuls/id/927644
- https://fortiguard.fortinet.com/encyclopedia/ips/54556
---

# QNAP VioStor NVR和QNAP NAS 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JMZ50oXVBHDp3e5TfOkP0PUmc9AhXXkhcOUdr_cT70V1W2pdAOy8BCFm0MKW_Nd3FmR_T2bbbQywR6kQmDDu6NNUY9pChvndReaF7A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：QNAP VioStor NVR和QNAP NAS
- **收录日期**：2013-06-08
- **PoC 状态**：Not yet public

## 描述

QNAP VioStor NVR和QNAP NAS都是台湾威联通（QNAP Systems）科技股份有限公司的产品。QNAP VioStor NVR是为基于IP的实时监控和视频录制提供的一套网络视频监控系统，用于零售、家庭办公、银行、酒店、工业、政府和教育机构行业。QNAP NAS是一套网络储存设备，用于家庭、SOHO族、以及中小企业用户。 QNAP VioStor NVR设备带有固件的4.0.3版本和QNAP NAS中的Surveillance Station Pro组件中的cgi-bin/pingping.cgi中存在漏洞。远程经过授权的攻击者可通过利用客户访问和放置在查询字符串中的shell元字符，利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.qnap.com/en/security-advisory/qsa-23-48
- https://www.exploit-db.com/exploits/38550
- https://avd.aliyun.com/detail?id=AVD-2013-0143
- https://www.akamai.com/blog/security-research/qnap-viostor-zero-day-vulnerability-spreading-mirai-patched
- https://nvd.nist.gov/vuln/detail/CVE-2013-0143
- https://www.hkcert.org/tc/security-bulletin/qnap-nas-remote-code-execution-vulnerabilities_20220428
- https://www.bleepingcomputer.com/news/security/qnap-viostor-nvr-vulnerability-actively-exploited-by-malware-botnet/
- https://op-c.net/blog/vulnerability-in-qnap-viostor-nvr-cve-2023-47565/
- https://www.kb.cert.org/vuls/id/927644
- https://fortiguard.fortinet.com/encyclopedia/ips/54556
