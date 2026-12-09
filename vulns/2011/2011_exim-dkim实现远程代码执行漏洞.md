---
title: Exim DKIM实现远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Exim DKIM
published: '2011-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Fq5j7_exXF30tnScXsdVIc2sucHvN38Q269y0D6Rm7ZksOuTS11drDSmYDMj6Xwk7uncJvrACjWJtaq98mRPDx9G
references:
- https://www.cnvd.org.cn/patchInfo/show/3869
- https://zone.ci/aliyun/ali_nvd/214253.html
- https://www.tenablecloud.cn/plugins/nessus/62706
- https://devco.re/blog/2017/12/11/Exim-RCE-advisory-CVE-2017-16943-en/
- https://cert.360.cn/static/files/CVE-2017-16943%20Exim-UAF%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E6%8A%A5%E5%91%8A.pdf
- https://xbow.com/blog/dead-letter-cve-2026-45185-xbow-found-rce-exim
- https://www.bleepingcomputer.com/news/security/new-critical-exim-mailer-flaw-allows-remote-code-execution/
- https://gbhackers.com/critical-exim-mailer-flaw/
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2011-1407
---

# Exim DKIM实现远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fq5j7_exXF30tnScXsdVIc2sucHvN38Q269y0D6Rm7ZksOuTS11drDSmYDMj6Xwk7uncJvrACjWJtaq98mRPDx9G) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Exim DKIM
- **收录日期**：2011-05-17
- **PoC 状态**：Not yet public

## 描述

Exim是英国剑桥大学开发的一个运行于Unix系统中的开源消息传送代理（MTA），它主要负责邮件的路由、转发和投递。 Exim 4.76之前的4.7x版本中的DKIM实现允许匹配DKIM的身份申请查询条目，而不仅是查询字符串。远程攻击者可以借助特制的身份执行任意代码或者访问文件系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/patchInfo/show/3869
- https://zone.ci/aliyun/ali_nvd/214253.html
- https://www.tenablecloud.cn/plugins/nessus/62706
- https://devco.re/blog/2017/12/11/Exim-RCE-advisory-CVE-2017-16943-en/
- https://cert.360.cn/static/files/CVE-2017-16943%20Exim-UAF%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E6%8A%A5%E5%91%8A.pdf
- https://xbow.com/blog/dead-letter-cve-2026-45185-xbow-found-rce-exim
- https://www.bleepingcomputer.com/news/security/new-critical-exim-mailer-flaw-allows-remote-code-execution/
- https://gbhackers.com/critical-exim-mailer-flaw/
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2011-1407
