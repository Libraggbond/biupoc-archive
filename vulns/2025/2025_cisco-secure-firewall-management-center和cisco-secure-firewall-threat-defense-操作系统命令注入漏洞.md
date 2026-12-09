---
title: Cisco Secure Firewall Management Center和Cisco Secure Firewall Threat Defense 操作系统命令注入漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: cisco
product: Cisco Secure Firewall Management Center和Cisco Secure Firewall Threat Defense
published: '2025-08-17 00:10:56'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z__uwGEOY0J3YCxwrnIfywuxXkf8hJvkuRSDaG0SwCbgVI8xBzvRdfiJkltVHAA28kwBRjYpe5zcc8xugvoXVSnKRe7Yzqh17zsJZqAlGFD3mO_LQ4XJSJsT2tEV-myeJtnJY7661EdGf4t7UgXJXDPFls4
references:
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-fmc-ftd-cmdinj-PhE7kmT.html
- https://avd.aliyun.com/detail?id=AVD-2025-20220
- https://stack.chaitin.com/vuldb/detail/575068c4-6bba-4106-9047-44450173278d
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-cmd-inject-S9ZM4EJf
- https://nvd.nist.gov/vuln/detail/CVE-2025-20220
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-fmc-cmd-inj-HCRLpFyN
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-cmd-inj-v3AWDqN7
---

# Cisco Secure Firewall Management Center和Cisco Secure Firewall Threat Defense 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z__uwGEOY0J3YCxwrnIfywuxXkf8hJvkuRSDaG0SwCbgVI8xBzvRdfiJkltVHAA28kwBRjYpe5zcc8xugvoXVSnKRe7Yzqh17zsJZqAlGFD3mO_LQ4XJSJsT2tEV-myeJtnJY7661EdGf4t7UgXJXDPFls4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Cisco Secure Firewall Management Center和Cisco Secure Firewall Threat Defense
- **收录日期**：2025-08-17 00:10:56
- **PoC 状态**：Not yet public

## 描述

Cisco Secure Firewall Management Center和Cisco Secure Firewall Threat Defense都是美国思科（Cisco）公司的产品。Cisco Secure Firewall Management Center是一个强大的网络安全管理工具。Cisco Secure Firewall Threat Defense是一个集成式防火墙平台。 Cisco Secure Firewall Management Center和Cisco Secure Firewall Threat Defense存在操作系统命令注入漏洞，该漏洞源于CLI命令输入验证不足，可能导致执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-fmc-ftd-cmdinj-PhE7kmT.html
- https://avd.aliyun.com/detail?id=AVD-2025-20220
- https://stack.chaitin.com/vuldb/detail/575068c4-6bba-4106-9047-44450173278d
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-cmd-inject-S9ZM4EJf
- https://nvd.nist.gov/vuln/detail/CVE-2025-20220
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-fmc-cmd-inj-HCRLpFyN
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-cmd-inj-v3AWDqN7
