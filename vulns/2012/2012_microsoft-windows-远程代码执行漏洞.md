---
title: Microsoft Windows 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2012-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3J0QLu1BOPzkjAbZQ64MOlLIKUr6Lf9sJCmq1uiwJEy1yB_aMJZCwuVc4vX3VXn8_YMoymbeBz4aRayyQDuo4DhVl9tK
references:
- https://zhuanlan.zhihu.com/p/714287242
- https://nic.bfa.edu.cn/info/1003/1465.htm
- https://www.bit.edu.cn/tzgg17/wlfw/331b19bd83ec4573bc9a8eea821a3713.htm
- https://www.ksyun.com/cms/notice/496.html
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-38077
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-38063
- https://www.cnblogs.com/yuzly/p/11485316.html
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2019-0708
- https://support.microsoft.com/en-us/topic/remote-code-execution-vulnerability-if-certain-types-are-specified-in-xoml-file-a19a0732-c73a-248e-7ca7-9c29b9bb6b86
- https://www.synack.com/exploits-explained/this-microsoft-windows-rce-vulnerability-gives-an-attacker-complete-control/
---

# Microsoft Windows 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3J0QLu1BOPzkjAbZQ64MOlLIKUr6Lf9sJCmq1uiwJEy1yB_aMJZCwuVc4vX3VXn8_YMoymbeBz4aRayyQDuo4DhVl9tK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2012-12-12
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。 Microsoft Windows XP SP2和SP3，Windows Server 2003 SP2，Windows Vista SP2，Windows Server 2008 SP2，R2和R2 SP1，Windows 7 Gold和SP1中存在漏洞。通过特制的文件名或子文件夹名触发使用未分配的内存作为复制操作的目标，远程攻击者可利用该漏洞执行任意代码，又名‘Windows文件名解析漏洞’。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/714287242
- https://nic.bfa.edu.cn/info/1003/1465.htm
- https://www.bit.edu.cn/tzgg17/wlfw/331b19bd83ec4573bc9a8eea821a3713.htm
- https://www.ksyun.com/cms/notice/496.html
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-38077
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-38063
- https://www.cnblogs.com/yuzly/p/11485316.html
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2019-0708
- https://support.microsoft.com/en-us/topic/remote-code-execution-vulnerability-if-certain-types-are-specified-in-xoml-file-a19a0732-c73a-248e-7ca7-9c29b9bb6b86
- https://www.synack.com/exploits-explained/this-microsoft-windows-rce-vulnerability-gives-an-attacker-complete-control/
