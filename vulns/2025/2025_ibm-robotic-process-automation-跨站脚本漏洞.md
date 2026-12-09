---
title: IBM Robotic Process Automation 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM Robotic Process Automation
published: '2025-01-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/euTDP4dAhOkfc9U3lmp1zO1SyLws5Jj0ur8mQKUqOszuOY81RHWdSQJDbZvD0mVttI0cA2GlKhKkQl107PDSa3Lai5xlRFepvyWEOg
references:
- https://www.ibm.com/support/pages/node/6597667
- https://exchange.xforce.ibmcloud.com/vulnerabilities/227124
- https://www.cnvd.org.cn/patchInfo/show/342326
- https://www.ibm.com/support/pages/security-bulletin-ibm-robotic-process-automation-vulnerable-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2022-38709
- https://avd.aliyun.com/detail?id=AVD-2017-1751
- https://exchange.xforce.ibmcloud.com/vulnerabilities/149883
- https://dbugs.ptsecurity.com/vulnerability/PT-2023-18575
- https://www.nsfocus.net/vulndb/68221
- https://rewterz.com/rewterz-news/rewterz-threat-advisory-multiple-ibm-robotic-process-automation-vulnerabilities
---

# IBM Robotic Process Automation 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/euTDP4dAhOkfc9U3lmp1zO1SyLws5Jj0ur8mQKUqOszuOY81RHWdSQJDbZvD0mVttI0cA2GlKhKkQl107PDSa3Lai5xlRFepvyWEOg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM Robotic Process Automation
- **收录日期**：2025-01-24
- **PoC 状态**：Not yet public

## 描述

IBM Robotic Process Automation是美国国际商业机器（IBM）公司的一种机器人流程自动化产品。可帮助您以传统 RPA 的轻松和速度大规模自动化更多业务和 IT 流程。 IBM Robotic Process Automation 21.0.0版本至21.0.7.19版本和23.0.0版本至23.0.19版本存在跨站脚本漏洞，该漏洞源于容易受到跨站脚本攻击，允许经过身份验证的用户在Web UI中嵌入任意JavaScript代码，从而改变预期功能导致受信任会话中的凭据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ibm.com/support/pages/node/6597667
- https://exchange.xforce.ibmcloud.com/vulnerabilities/227124
- https://www.cnvd.org.cn/patchInfo/show/342326
- https://www.ibm.com/support/pages/security-bulletin-ibm-robotic-process-automation-vulnerable-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2022-38709
- https://avd.aliyun.com/detail?id=AVD-2017-1751
- https://exchange.xforce.ibmcloud.com/vulnerabilities/149883
- https://dbugs.ptsecurity.com/vulnerability/PT-2023-18575
- https://www.nsfocus.net/vulndb/68221
- https://rewterz.com/rewterz-news/rewterz-threat-advisory-multiple-ibm-robotic-process-automation-vulnerabilities
