---
title: Bitbucket Server and Data Center 命令注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: atlassian
product: Bitbucket Server and Data Center
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6HlCrdpDHIr8XmiGxn5JU0U_NT8L3937AdY742G-JGmtTqp33EuvPHrNaIfeI3oHsrdH_qh_4jVdYPc9MczUPv5m6S5mlxYaqsrT
references:
- https://www.njucm.edu.cn/its/2023/0605/c4052a113732/page.htm
- https://www.linktech.com.tw/post/linktech-bitbucket-server-data-center-cve-2022-43781
- https://confluence.atlassian.com/bitbucketserver/bitbucket-server-and-data-center-security-advisory-2022-11-16-1180141667.html
- https://www.qianxin.com/news/detail?news_id=7345
- https://qkl.seebug.org/vuldb/ssvid-99611
- https://www.sentinelone.com/vulnerability-database/cve-2022-36804/
- https://avd.aliyun.com/detail?id=AVD-2022-43781
- https://www.rapid7.com/blog/post/2022/09/20/cve-2022-36804-easily-exploitable-vulnerability-in-atlassian-bitbucket-server-and-data-center/
- https://community.atlassian.com/forums/Bitbucket-articles/Bitbucket-Server-amp-Data-Center-Critical-severity-command/ba-p/2116123
- https://www.tenable.com/plugins/nessus/170143
---

# Bitbucket Server and Data Center 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6HlCrdpDHIr8XmiGxn5JU0U_NT8L3937AdY742G-JGmtTqp33EuvPHrNaIfeI3oHsrdH_qh_4jVdYPc9MczUPv5m6S5mlxYaqsrT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：Bitbucket Server and Data Center
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

多个Bitbucket Server and Data Center的API站点存在命令注入漏洞，此漏洞是对用户输入的URI验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.njucm.edu.cn/its/2023/0605/c4052a113732/page.htm
- https://www.linktech.com.tw/post/linktech-bitbucket-server-data-center-cve-2022-43781
- https://confluence.atlassian.com/bitbucketserver/bitbucket-server-and-data-center-security-advisory-2022-11-16-1180141667.html
- https://www.qianxin.com/news/detail?news_id=7345
- https://qkl.seebug.org/vuldb/ssvid-99611
- https://www.sentinelone.com/vulnerability-database/cve-2022-36804/
- https://avd.aliyun.com/detail?id=AVD-2022-43781
- https://www.rapid7.com/blog/post/2022/09/20/cve-2022-36804-easily-exploitable-vulnerability-in-atlassian-bitbucket-server-and-data-center/
- https://community.atlassian.com/forums/Bitbucket-articles/Bitbucket-Server-amp-Data-Center-Critical-severity-command/ba-p/2116123
- https://www.tenable.com/plugins/nessus/170143
