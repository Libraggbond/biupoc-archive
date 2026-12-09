---
title: 华为-SSLVPN 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 华为
product: ssl
published: '2024-12-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PQYH-LiacNUC1sxVPEpdHByCWwbJId7pRBcwI-S5oUpWnFAzfeeYFPabynmotvhAdCe6WhHyk3wNTB4PSN4or3k
references:
- https://www.secevery.com/toBugInfo?id=1866013634776055809
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/README.md
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2012-015757
- https://trustcomputing.com.cn/bbs/viewthread.php?tid=444
- https://bbs.huaweicloud.com/blogs/158109
---

# 华为-SSLVPN 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PQYH-LiacNUC1sxVPEpdHByCWwbJId7pRBcwI-S5oUpWnFAzfeeYFPabynmotvhAdCe6WhHyk3wNTB4PSN4or3k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：ssl
- **收录日期**：2024-12-09
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1866013634776055809
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/README.md
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2012-015757
- https://trustcomputing.com.cn/bbs/viewthread.php?tid=444
- https://bbs.huaweicloud.com/blogs/158109
