---
title: Zimbra Collaboration Suite 协同办公系统 sfdc_preauth.jsp 文件服务器端请求伪造漏洞
cve: ''
severity: 高危
type: SSRF
vendor: zimbra
product: Zimbra
published: '2023-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bDDyvaxZ6xujsuEdWVFbVZ3bv6VkUkHAqAgqME7Uc3XLOEI7YyrHEKxZBEPaikXY6gIJScmsbQPk2xH7Njn548Ct1GyOetNz1PPLBPZc761DGYEVPsIp83VwEsPIZ5rA3eVCXyw8PEwHwiGFJ7-ptxxxzQYYNmkFzI7nXb00
references:
- https://github.com/emadshanab/goby-poc6/blob/master/Zimbra-Collaboration-Suite-sfdc_preauth.jsp-SSRF.json
- https://s4e.io/tools/zimbra-collaboration-suite-server-side-request-forgery
- https://www.tenable.com/plugins/nessus/178616
- https://vuldb.com/?id.233233
- https://www.tenablecloud.cn/plugins/nessus/178617
- https://stack.watch/product/zimbra/collaboration/
- https://nvd.nist.gov/vuln/detail/CVE-2023-29382
---

# Zimbra Collaboration Suite 协同办公系统 sfdc_preauth.jsp 文件服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bDDyvaxZ6xujsuEdWVFbVZ3bv6VkUkHAqAgqME7Uc3XLOEI7YyrHEKxZBEPaikXY6gIJScmsbQPk2xH7Njn548Ct1GyOetNz1PPLBPZc761DGYEVPsIp83VwEsPIZ5rA3eVCXyw8PEwHwiGFJ7-ptxxxzQYYNmkFzI7nXb00) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SSRF
- **影响产品**：Zimbra
- **收录日期**：2023-06-12
- **PoC 状态**：Not yet public

## 描述

Zimbra Collaboration Suite（ZCS）是美国Synacor公司的一款开源协同办公套件。该产品包括WebMail、日历、通信录等。Zimbra协同办公系统sfdc_preauth.jsp文件存在SSRF漏洞，攻击者可利用漏洞对内网进行端口探测等攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/emadshanab/goby-poc6/blob/master/Zimbra-Collaboration-Suite-sfdc_preauth.jsp-SSRF.json
- https://s4e.io/tools/zimbra-collaboration-suite-server-side-request-forgery
- https://www.tenable.com/plugins/nessus/178616
- https://vuldb.com/?id.233233
- https://www.tenablecloud.cn/plugins/nessus/178617
- https://stack.watch/product/zimbra/collaboration/
- https://nvd.nist.gov/vuln/detail/CVE-2023-29382
