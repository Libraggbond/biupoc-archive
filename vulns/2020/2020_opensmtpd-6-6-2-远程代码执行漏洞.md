---
title: OpenSMTPD < 6.6.2 远程代码执行漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: openbsd
product: OpenSMTPD
published: '2020-01-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PqG01y0OF2-uL_Ho25K8TmWjTkUO83jStZ3RKVNFijBCthgpngO9HfkXmD-htRLC-Znk7cB5Nwngd0JFJN8GGpYKPZPW
references:
- https://nvd.nist.gov/vuln/detail/CVE-2020-7247
- https://www.qualys.com/2020/01/28/cve-2020-7247/lpe-rce-opensmtpd.txt
- https://github.com/vulhub/vulhub/blob/master/opensmtpd/CVE-2020-7247/README.md
- https://blog.qualys.com/vulnerabilities-threat-research/2020/01/29/openbsd-opensmtpd-remote-code-execution-vulnerability-cve-2020-7247
- https://www.exploit-db.com/exploits/47984
- https://github.com/SimonSchoeni/CVE-2020-7247-POC
- https://materials.rangeforce.com/tutorial/2020/02/11/OpenSMTPD/
- https://www.sentinelone.com/vulnerability-database/cve-2020-7247/
- https://vulners.com/openvas/OPENVAS:1361412562310153183
- https://stack.chaitin.com/vuldb/detail/72d2d0ba-c6d1-496a-ac2f-4d1c9f803893
---

# OpenSMTPD < 6.6.2 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PqG01y0OF2-uL_Ho25K8TmWjTkUO83jStZ3RKVNFijBCthgpngO9HfkXmD-htRLC-Znk7cB5Nwngd0JFJN8GGpYKPZPW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：OpenSMTPD
- **收录日期**：2020-01-30
- **PoC 状态**：Not yet public

## 描述

smtp_mailaddr在OpenSMTPD 6.6 smtp_session.c，如在OpenBSD的6.6和其它产品中使用的，允许远程攻击者通过制作SMTP会话执行任意命令为根，通过在MAIL FROM字段shell字符所证明。这会影响&ldquo;注释掉&rdquo;默认配置。这个问题的存在，因为在输入验证失败的不正确的返回值。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2020-7247
- https://www.qualys.com/2020/01/28/cve-2020-7247/lpe-rce-opensmtpd.txt
- https://github.com/vulhub/vulhub/blob/master/opensmtpd/CVE-2020-7247/README.md
- https://blog.qualys.com/vulnerabilities-threat-research/2020/01/29/openbsd-opensmtpd-remote-code-execution-vulnerability-cve-2020-7247
- https://www.exploit-db.com/exploits/47984
- https://github.com/SimonSchoeni/CVE-2020-7247-POC
- https://materials.rangeforce.com/tutorial/2020/02/11/OpenSMTPD/
- https://www.sentinelone.com/vulnerability-database/cve-2020-7247/
- https://vulners.com/openvas/OPENVAS:1361412562310153183
- https://stack.chaitin.com/vuldb/detail/72d2d0ba-c6d1-496a-ac2f-4d1c9f803893
