---
title: 多款Symantec产品远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Symantec
published: '2015-01-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iBQF7ahOy7HSA0rZRB00udg4s_HWdlYR4d_8QGpW9_UhcpTK18rLAeFPmNg6I91ebggP6RNl3mEUwcS_OUy3dGMDGmETB4U
references:
- https://www.hkcert.org/tc/security-bulletin/symantec-products-remote-code-execution-vulnerability
- https://www.hkcert.org/security-bulletin/symantec-products-multiple-vulnerabilities
- https://gbhackers.com/critical-rce-vulnerability/
- https://www.hkcert.org/security-bulletin/symantec-products-multiple-vulnerabilities-3
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/36774
- https://www.h3c.com/cn/d_201603/920841_30003_0.htm
- https://www.anquanke.com/post/id/86268
- https://www.govcert.gov.hk/en/alerts_detail.php?id=98
- https://www.lrqa.com/en/cyber-labs/remote-code-execution-in-broadcom-altiris-irm/
- https://www.securityweek.com/critical-flaws-expose-symantec-customers-remote-attacks/amp/
---

# 多款Symantec产品远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iBQF7ahOy7HSA0rZRB00udg4s_HWdlYR4d_8QGpW9_UhcpTK18rLAeFPmNg6I91ebggP6RNl3mEUwcS_OUy3dGMDGmETB4U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Symantec
- **收录日期**：2015-01-21
- **PoC 状态**：Not yet public

## 描述

Symantec Critical System Protection（SCSP）和Symantec Data Center Security: Server Advanced（SDCS:SA）都是美国赛门铁克（Symantec）公司的安全产品。SCSP是一套入侵检测和防御系统；SDCS:SA为软件定义数据中心的物理和虚拟服务器提供了安全防护。 多款Symantec产品中存在远程代码执行漏洞，该漏洞源于程序没有正确验证客户端上传的日志文件的内容。攻击者可利用该漏洞以提升的权限获取命令编辑器的访问权限，执行任意代码。以下产品和版本受到影响：SCSP 5.2.9.x版本，Symantec Data Center Security: Server Advanced 6.0版本和6.0 MP1版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hkcert.org/tc/security-bulletin/symantec-products-remote-code-execution-vulnerability
- https://www.hkcert.org/security-bulletin/symantec-products-multiple-vulnerabilities
- https://gbhackers.com/critical-rce-vulnerability/
- https://www.hkcert.org/security-bulletin/symantec-products-multiple-vulnerabilities-3
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/36774
- https://www.h3c.com/cn/d_201603/920841_30003_0.htm
- https://www.anquanke.com/post/id/86268
- https://www.govcert.gov.hk/en/alerts_detail.php?id=98
- https://www.lrqa.com/en/cyber-labs/remote-code-execution-in-broadcom-altiris-irm/
- https://www.securityweek.com/critical-flaws-expose-symantec-customers-remote-attacks/amp/
