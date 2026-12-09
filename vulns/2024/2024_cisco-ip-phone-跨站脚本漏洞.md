---
title: Cisco IP Phone 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: cisco
product: Cisco IP Phone
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MEIvi9zsUwAfUSo1j6wqk0PPgcckjMre2IznQ8ezplJOuPiV1JiRQ-jtqxOC42t2IKmmnoVMzFZrOrTj
references:
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-mpp-xss-8tAV2TvF
- https://www.tenablecloud.cn/plugins/nessus/211396
- https://www.cnvd.org.cn/patchInfo/show/618061
- https://www.sxxdckj.com/cms/a/Cisco-IP-Phone-kua-zhan-jue-ben-lou-dong.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-uipphone-xss-NcmUykqA
- https://www.knowsafe.com/ti/info/0/990407
- https://avd.aliyun.com/product?prod=ip_phone_8865_firmware&page=-114
- https://cvepremium.circl.lu/vuln/cnvd-2015-04702
- https://cve.imfht.com/detail/CVE-2016-1476
- https://www.hkcert.org/tc/security-bulletin/cisco-unified-ip-phone-multiple-vulnerabilities
---

# Cisco IP Phone 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MEIvi9zsUwAfUSo1j6wqk0PPgcckjMre2IznQ8ezplJOuPiV1JiRQ-jtqxOC42t2IKmmnoVMzFZrOrTj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Cisco IP Phone
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

Cisco IP Phone是美国思科（Cisco）公司的一个硬件设备。提供通话功能的IP电话。 Cisco IP Phone存在跨站脚本漏洞，该漏洞源于受影响设备的WebUI未正确验证用户提供的输入。经过身份验证的远程攻击者对用户发起存储型跨站脚本(XSS)攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-mpp-xss-8tAV2TvF
- https://www.tenablecloud.cn/plugins/nessus/211396
- https://www.cnvd.org.cn/patchInfo/show/618061
- https://www.sxxdckj.com/cms/a/Cisco-IP-Phone-kua-zhan-jue-ben-lou-dong.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-uipphone-xss-NcmUykqA
- https://www.knowsafe.com/ti/info/0/990407
- https://avd.aliyun.com/product?prod=ip_phone_8865_firmware&page=-114
- https://cvepremium.circl.lu/vuln/cnvd-2015-04702
- https://cve.imfht.com/detail/CVE-2016-1476
- https://www.hkcert.org/tc/security-bulletin/cisco-unified-ip-phone-multiple-vulnerabilities
